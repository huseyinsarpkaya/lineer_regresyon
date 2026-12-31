import csv
import json
import math
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
THETA_FILE = PROJECT_DIR / "thetas.json"
DATA_FILE = PROJECT_DIR / "data.csv"


def estimate_price(mileage, theta0, theta1):
	"""subject hipotez"""
	return theta0 + (theta1 * mileage)


def read_dataset(path):
	"""csv'yi okur, kilometre ve fiyat listelerini döndürür."""
	mileages = []
	prices = []
	with open(path, encoding="utf-8-sig") as file:
		reader = csv.DictReader(file)
		try:
			for row in reader:
				try:
					km = float(row["km"])
					price = float(row["price"])
					if not math.isfinite(km) or not math.isfinite(price):
						raise ValueError("sayı sonlu değil")
					if km < 0 or price < 0:
						raise ValueError("negatif değer")
					mileages.append(km)
					prices.append(price)
				except KeyError:
					raise ValueError("CSV'de 'km' ve 'price' sütunları olmalı")
				except (TypeError, ValueError):
					raise ValueError(f"CSV'nin {reader.line_num}. satırı geçersiz")
		except csv.Error:
			raise ValueError("CSV dosyası bozuk, okunamadı")
		except UnicodeDecodeError:
			raise ValueError("CSV bir metin dosyası değil")
	if not mileages:
		raise ValueError("CSV'de veri yok")
	return mileages, prices


def save_thetas(theta0, theta1):
	"""θ'ları dosyaya yazar."""
	with open(THETA_FILE, "w") as file:
		json.dump({"theta0": theta0 ,"theta1": theta1}, file, indent = 4)


def load_thetas():
	"""θ'ları okur. Eğitim yapılmadıysa ikisi de 0'dır."""
	try:
		with open(THETA_FILE) as file:
			data = json.load(file)
	except FileNotFoundError:
		return 0.0, 0.0
	except RecursionError:
		raise ValueError("thetas.json çok derin iç içe")
	if not isinstance(data, dict):
		raise ValueError("thetas.json bir sözlük olmalı")
	if "theta0" not in data or "theta1" not in data:
		raise ValueError("thetas.json'da theta0 ve theta1 olmalı")
	theta0 = data["theta0"]
	theta1 = data["theta1"]
	for value in (theta0, theta1):
		if isinstance(value, bool) or not isinstance(value, (int, float)):
			raise ValueError("theta'lar sayı olmalı")
		try:
			finite = math.isfinite(value)
		except OverflowError:
			finite = False
		if not finite:
			raise ValueError("theta'lar sonlu olmalı")
	return theta0, theta1