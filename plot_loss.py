"""Bonus: training sırasında loss'un adım adım nasıl düştüğünü gösterir."""

import math
import sys

from model import DATA_FILE, read_dataset
from train import ITERATIONS, LEARNING_RATE, gradient_descent, normalize

try:
	import matplotlib.pyplot as plt
except ModuleNotFoundError:
	sys.exit("Hata: matplotlib kurulu değil: pip install -r requirements.txt")


def main():
	try:
		mileages, prices = read_dataset(DATA_FILE)
		normalized, _, _ = normalize(mileages)
	except OSError as error:
		sys.exit(f"Hata: data.csv okunamadı: {error.strerror}")
	except ValueError as error:
		sys.exit(f"Hata: {error}")
	history = []
	try:
		gradient_descent(normalized, prices, history)
	except OverflowError:
		sys.exit("Hata: değerler hesaplanamayacak kadar büyük")
	if not math.isfinite(history[-1]):
		sys.exit("Hata: training başarısız oldu, loss sonlu değil")

	kisa = history[:400]
	plt.plot(range(len(kisa)), kisa)
	plt.axhline(history[-1], color="red", linestyle="--",
		label=f"son loss = {history[-1]:.0f}")
	top = history[-1] + (history[0] - history[-1]) / 10
	if top <= 0:
		top = 1
	plt.ylim(0, top)
	plt.ticklabel_format(style="plain", axis="y")
	plt.title(f"Training loss (learning rate = {LEARNING_RATE}, "
		f"ilk {len(kisa)} / {ITERATIONS} adım)")
	plt.xlabel("İterasyon")
	plt.ylabel("Loss (MSE / 2)")
	plt.legend()
	plt.grid(True, alpha=0.3)
	plt.tight_layout()
	plt.show()


if __name__ == "__main__":
	main()
