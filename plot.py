"""Bonus: veriyi ve regresyon doğrusunu aynı grafikte gösterir."""

import sys

from model import DATA_FILE, THETA_FILE, estimate_price, load_thetas, read_dataset

try:
	import matplotlib.pyplot as plt
except ModuleNotFoundError:
	sys.exit("Hata: matplotlib kurulu değil: pip install -r requirements.txt")


def main():
	try:
		mileages, prices = read_dataset(DATA_FILE)
	except OSError as error:
		sys.exit(f"Hata: data.csv okunamadı: {error.strerror}")
	except ValueError as error:
		sys.exit(f"Hata: {error}")
	trained = THETA_FILE.exists()
	if trained:
		try:
			theta0, theta1 = load_thetas()
		except ValueError:
			sys.exit("Hata: thetas.json bozuk, train.py'yi tekrar çalıştırın")
		except OSError as error:
			sys.exit(f"Hata: thetas.json okunamadı: {error.strerror}")

	plt.scatter(mileages, prices, label="veri (data.csv)")
	if trained:
		line_km = [min(mileages), max(mileages)]
		line_price = [estimate_price(km, theta0, theta1) for km in line_km]
		plt.plot(line_km, line_price, color="red", label="regresyon doğrusu")
		plt.title(f"fiyat = {theta0:.2f} + ({theta1:.6f} × km)")
	else:
		plt.title("Model henüz eğitilmedi (önce train.py'yi çalıştırın)")
	plt.xlabel("Kilometre (km)")
	plt.ylabel("Fiyat")
	plt.legend()
	plt.grid(True, alpha=0.3)
	plt.show()


if __name__ == "__main__":
	main()
