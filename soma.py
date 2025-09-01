import unittest
import tkinter as tk


def soma(a, b):
    return a + b


class TestSoma(unittest.TestCase):
    def test_soma_positivos(self):
        self.assertEqual(soma(2, 3), 5)


def test_soma_negativos(self):
    self.assertEqual(soma(-2, -3), -5)



def calcular():
    a = int(entrada_a.get())
    b = int(entrada_b.get())
    resul .config(text = f"Resultado(soma {a + b})")


janela = tk.Tk()
janela.title("Soma")
janela.geometry("600x200")

tk.Label(janela, text = "Primeiro número:").pack()
entrada_a = tk.Entry(janela)
entrada_a.pack()


tk.Label(janela, text = "Segundo número:").pack()
entrada_b = tk.Entry(janela)
entrada_b.pack()

tk.Button(janela, text="somar", command=calcular).pack()

resul = tk.Label(janela, text="")
resul.pack()

janela.mainloop()


if __name__ == "__main__":
    unittest.main()