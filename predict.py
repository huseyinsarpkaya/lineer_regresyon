"""Tahmin programı"""

import math
import sys

from model import estimate_price, load_thetas


def ask_mileage():
	"""Kilometreyi sorar, geçersizse programı mesajla bitirir."""
	try:
		mileage = float(input("Kilometre: "))
	except ValueError:
		sys.exit("Hata: kilometre bir sayı olmalı (örnek: 50000)")
	except (EOFError, KeyboardInterrupt):
		sys.exit("\nİptal edildi")
	if not math.isfinite(mileage) or mileage < 0:
		sys.exit("Hata: kilometre 0 veya daha büyük bir sayı olmalı")
	return mileage


def main():
	try:
		theta0, theta1 = load_thetas()
	except ValueError:
		sys.exit("Hata: thetas.json bozuk, train.py'yi tekrar çalıştırın")
	except OSError as error:
		sys.exit(f"Hata: thetas.json okunamadı: {error.strerror}")
	mileage = ask_mileage()
	price = estimate_price(mileage, theta0, theta1)
	if not math.isfinite(price):
		sys.exit("Hata: bu kilometre için tahmin hesaplanamadı")
	print(f"{mileage:.0f} km için tahmini fiyat: {price:.2f}")
	if price < 0:
		print("Uyarı: model bu kilometre için anlamlı bir tahmin veremiyor.")


if __name__ == "__main__":
	main()