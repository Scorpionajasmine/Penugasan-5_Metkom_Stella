import argparse
import math

def luas_lingkaran(r):
    return math.pi * r**2

def keliling_lingkaran(r):
    return 2 * math.pi * r

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Hitung luas dan keliling lingkaran")
    parser.add_argument("radius", type=float, help="Jari-jari lingkaran")
    parser.add_argument("--mode", choices=["luas", "keliling"], default="luas",
                        help="Pilih mode perhitungan (default: luas)")

    args = parser.parse_args()

    if args.mode == "luas":
        print(f"Luas lingkaran = {luas_lingkaran(args.radius):.2f}")
    else:
        print(f"Keliling lingkaran = {keliling_lingkaran(args.radius):.2f}")
