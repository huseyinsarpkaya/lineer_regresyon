"""Bonus: modelin tahminlerinin ne kadar isabetli olduğunu hesaplar."""

import math
import sys

from model import DATA_FILE, THETA_FILE, estimate_price, load_thetas, read_dataset


def main():
	if not THETA_FILE.exists():
		sys.exit("Hata: önce train.py'yi çalıştırın")
	try:
		mileages, prices = read_dataset(DATA_FILE)
	except OSError as error:
		sys.exit(f"Hata: data.csv okunamadı: {error.strerror}")
	except ValueError as error:
		sys.exit(f"Hata: {error}")
	try:
		theta0, theta1 = load_thetas()
	except ValueError:
		sys.exit("Hata: thetas.json bozuk, train.py'yi tekrar çalıştırın")
	except OSError as error:
		sys.exit(f"Hata: thetas.json okunamadı: {error.strerror}")
	m = len(prices)
	mean_price = sum(prices) / m
	total_abs = 0.0
	model_error = 0.0
	mean_error = 0.0
	try:
		for km, price in zip(mileages, prices):
			error = estimate_price(km, theta0, theta1) - price
			total_abs += abs(error)
			model_error += error ** 2
			mean_error += (price - mean_price) ** 2
	except OverflowError:
		sys.exit("Hata: değerler hesaplanamayacak kadar büyük")
	print(f"MAE  = {total_abs / m:.2f}")
	print(f"RMSE = {math.sqrt(model_error / m):.2f}")
	if mean_error == 0:
		print("R2   = tanımsız (bütün fiyatlar aynı)")
	else:
		print(f"R2   = {1 - model_error / mean_error:.4f}")


if __name__ == "__main__":
	main()