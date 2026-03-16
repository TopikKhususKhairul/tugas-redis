# Aplikasi Inventaris Gudang dengan Redis
# Nama  : Muhammad Khairul Iqbal
# NIM   : 2311082029
# Kelas : TRPL 3B


from dataclasses import dataclass
from typing import Dict

import redis

@dataclass
class Product:
    id_produk: str
    nama_barang: str
    stok: int
    harga: int
    kategori: str

    def to_dict(self) -> Dict[str, str]:
        return {
            "id_produk": self.id_produk,
            "nama_barang": self.nama_barang,
            "stok": str(self.stok),
            "harga": str(self.harga),
            "kategori": self.kategori,
        }

    @classmethod
    def from_dict(cls, data: Dict[bytes, bytes]) -> "Product":
        decoded = {k.decode(): v.decode() for k, v in data.items()}
        return cls(
            id_produk=decoded.get("id_produk", ""),
            nama_barang=decoded.get("nama_barang", ""),
            stok=int(decoded.get("stok", "0")),
            harga=int(decoded.get("harga", "0")),
            kategori=decoded.get("kategori", ""),
        )

REDIS_KEY_BASE = "inventory"

def main() -> None:
    r = redis.Redis(host="localhost", port=6379, db=0, decode_responses=False)

    products = [
        Product(id_produk="PRD001", nama_barang="Laptop ThinkPad", stok=10, harga=15000000, kategori="Hardware"),
        Product(id_produk="PRD002", nama_barang="Monitor 24 Inch", stok=15, harga=2500000, kategori="Accessories"),
        Product(id_produk="PRD003", nama_barang="Keyboard Mechanical", stok=50, harga=800000, kategori="Accessories"),
        Product(id_produk="PRD004", nama_barang="Router Mikrotik", stok=5, harga=1200000, kategori="Networking"),
        Product(id_produk="PRD005", nama_barang="SSD 1TB NVMe", stok=20, harga=1800000, kategori="Storage"),
    ]

    for product in products:
        key = f"{REDIS_KEY_BASE}:{product.id_produk}"
        r.hset(key, mapping=product.to_dict())

    print("=== DATA INVENTARIS GUDANG (DARI REDIS) ===")
    for product in products:
        key = f"{REDIS_KEY_BASE}:{product.id_produk}"
        stored = r.hgetall(key)
        if stored:
            p = Product.from_dict(stored)
            print(f"[{p.id_produk}] {p.nama_barang} | Stok: {p.stok} | Harga: Rp{p.harga:,}")

if __name__ == "__main__":
    main()