"""Eğitim programı: θ0 ve θ1'i gradient descent ile bulur."""

import math
import sys

from model import estimate_price, DATA_FILE, read_dataset, save_thetas

LEARNING_RATE = 0.5
ITERATIONS = 1000


def normalize(mileages):
	"""Kilometreleri 0-1 arasına çeker."""
	low = min(mileages)
	high = max(mileages)
	if low == high:
		raise ValueError("en az iki farklı kilometre değeri gerekli")
	normalized = []
	for mileage in mileages:
		normalized.append((mileage - low) / (high - low))
	return normalized, low, high


def compute_gradients(mileages, prices, theta0, theta1):
	"""Ortalama gradyanları hesaplar."""
	m = len(mileages)
	sum0 = 0.0
	sum1 = 0.0
	for km, price in zip(mileages, prices):
		error = estimate_price(km, theta0, theta1) - price
		sum0 += error
		sum1 += error * km
	grad0 = sum0 / m
	grad1 = sum1 / m
	return grad0, grad1


def compute_cost(mileages, prices, theta0, theta1):
	"""Loss (MSE / 2): modelin ne kadar yanlış olduğunu tek sayıyla ölçer."""
	m = len(mileages)
	total = 0.0
	for km, price in zip(mileages, prices):
		error = estimate_price(km, theta0, theta1) - price
		total += error ** 2
	return total / (2 * m)


def gradient_descent(mileages, prices, history=None):
	"""Hatayı adım adım azaltarak θ0 ve θ1'i bulur.

	history bir liste olarak verilirse her adımın loss'u ona eklenir."""
	theta0 = 0.0
	theta1 = 0.0
	for _ in range(ITERATIONS):
		if history is not None:
			history.append(compute_cost(mileages, prices, theta0, theta1))
		grad0, grad1 = compute_gradients(mileages, prices, theta0, theta1)
		tmp_theta0 = LEARNING_RATE * grad0
		tmp_theta1 = LEARNING_RATE * grad1
		theta0 -= tmp_theta0
		theta1 -= tmp_theta1
	return theta0, theta1


def denormalize(theta0, theta1, low, high):
	"""0-1 ölçeğindeki θ'ları gerçek km'ye çevirir."""
	real_theta1 = theta1 / (high - low)
	real_theta0 = theta0 - real_theta1 * low
	return real_theta0, real_theta1


def main():
	try:
		mileages, prices = read_dataset(DATA_FILE)
		normalized, low, high = normalize(mileages)
	except OSError as error:
		sys.exit(f"Hata: data.csv okunamadı: {error.strerror}")
	except ValueError as error:
		sys.exit(f"Hata: {error}")
	theta0, theta1 = gradient_descent(normalized, prices)
	theta0, theta1 = denormalize(theta0, theta1, low, high)
	if not math.isfinite(theta0) or not math.isfinite(theta1):
		sys.exit("Hata: training başarısız oldu, θ'lar sonlu değil (veriyi kontrol edin)")
	try:
		save_thetas(theta0, theta1)
	except OSError as error:
		sys.exit(f"Hata: theta'lar kaydedilemedi: {error.strerror}")
	print(f"theta0 = {theta0}")
	print(f"theta1 = {theta1}")


if __name__ == "__main__":
	main()