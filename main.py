def input_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input harus berupa angka! Coba lagi.")


def hitung(angka1, operator, angka2):
    if operator == "+":
        return angka1 + angka2
    elif operator == "-":
        return angka1 - angka2
    elif operator == "*":
        return angka1 * angka2
    elif operator == "/":
        if angka2 == 0:
            return "Error: tidak bisa membagi dengan nol"
        return angka1 / angka2
    elif operator == "**":
        return angka1 ** angka2
    elif operator == "%":
        if angka2 == 0:
            return "Error: tidak bisa membagi dengan nol"
        return angka1 % angka2
    else:
        return "Operator tidak valid"


def main():
    print("=== KALKULATOR SEDERHANA ===")
    angka1 = float(input("Masukkan angka pertama: "))
    operator = input("Pilih operator (+, -, *, /, **, %): ")
    angka2 = float(input("Masukkan angka kedua: "))
    print("Hasil:", hitung(angka1, operator, angka2))


if __name__ == "__main__":
    main()
