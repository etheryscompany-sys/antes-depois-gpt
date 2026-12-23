"""Execute com python -m unittest discover -s testes. Sem fotos de pessoas."""
import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills/antes-depois-gpt/scripts"))
from render import assinatura_contorno, conferir_contorno, momentos_contorno


class RevisaoContorno(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.trab = Path(tmp.name) / "_ad"
        self.trab.mkdir()
        self.folha = self.trab / "previa_v01.jpg"
        self.folha.write_bytes(b"folha")
        self.estado = {"angulos": {"frente": {}}}
        segs = []
        for fase, ini, fim in [("antes", 0, 5.2), ("depois", 5.2, 10.2)]:
            (self.trab.parent / fase).write_bytes(fase.encode())
            self.estado["angulos"]["frente"][fase] = {"arquivo": fase, "recorte": []}
            segs.append({"ini": ini, "fim": fim, "tipo": "foto", "estado": fase,
                         "angulo": "frente", "camera": {"de": [0, 0, 1], "para": [0, 0, 1]}})
        self.plano = {"areas": ["a", "b"], "eventos": {"corte": 5.2}, "segmentos": segs,
                      "marcas": [{"area": a, "ini": i, "crescer": .8, "itens": [{}], "fim": 5.2}
                                 for a, i in [("a", .8), ("b", 1.9)]]}

    def registrar(self):
        reg = {"folha": self.folha.name, "assinatura": assinatura_contorno(
            self.trab, self.estado, self.plano, self.folha)}
        (self.trab / "revisao-contorno.json").write_text(json.dumps(reg), encoding="utf8")

    def conferir(self):
        conferir_contorno(self.trab, self.estado, self.plano, self.folha.name)

    def test_momentos(self):
        tempos = [round(t, 2) for t, _ in momentos_contorno(self.plano)]
        self.assertEqual(tempos, [0, 1.2, 2.3, 5.17, 7.7])

    def test_vinculo(self):
        with self.assertRaisesRegex(SystemExit, "PENDENTE"):
            self.conferir()
        self.registrar()
        self.conferir()
        with self.assertRaisesRegex(SystemExit, "PENDENTE"):
            conferir_contorno(self.trab, self.estado, self.plano, None)
        self.plano["titulo"] = "mudou"
        with self.assertRaisesRegex(SystemExit, "PENDENTE"):
            self.conferir()
        self.registrar()
        (self.trab.parent / "antes").write_bytes(b"imagem substituida")
        with self.assertRaisesRegex(SystemExit, "PENDENTE"):
            self.conferir()
        self.registrar()
        self.folha.write_bytes(b"outra folha")
        with self.assertRaisesRegex(SystemExit, "PENDENTE"):
            self.conferir()

    def test_ritmo_camera_e_regioes(self):
        original = self.plano
        for campo, valor, erro in [("crescer", .3, "acelerado"), ("ini", .2, "acelerado"),
                                    ("itens", [], "incompleto")]:
            self.plano = copy.deepcopy(original)
            self.plano["marcas"][0][campo] = valor
            self.registrar()
            with self.assertRaisesRegex(SystemExit, erro):
                self.conferir()
        self.plano = copy.deepcopy(original)
        self.plano["segmentos"][0]["camera"]["para"][2] = 1.2
        self.registrar()
        with self.assertRaisesRegex(SystemExit, "câmera"):
            self.conferir()
        self.plano = copy.deepcopy(original)
        self.plano["segmentos"][1]["fim"] -= 1
        self.registrar()
        with self.assertRaisesRegex(SystemExit, "acelerado"):
            self.conferir()
