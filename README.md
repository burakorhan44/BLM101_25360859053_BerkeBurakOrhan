# Accumulator CPU Simülatörü

Bilgisayar Mühendisliğine Giriş dersi kapsamında hazırlanan, akümülatör (`AC`) tabanlı basit bir işlemci simülatörü ve sunum materyalidir.

## Genel Bakış

Akümülatör mimarisinde aritmetik ve mantık işlemlerinin ara ve ana sonuçları, genel amaçlı birden fazla yazmaç yerine doğrudan **Akümülatör (`AC`)** yazmacında tutulur. Bu yaklaşım, özellikle tek adresli komut yapılarında komut boyutunu sade tutar ve temel işlemci çalışma döngüsünü adım adım gözlemlemeyi kolaylaştırır.

### Temel Bileşenler
* **AC (Accumulator):** Hesaplamaların ve ara sonuçların tutulduğu ana yazmaç.
* **PC (Program Counter):** Çalıştırılacak sıradaki komutun indeksini/adresini tutar.
* **ZF (Zero Flag):** `AC` değeri `0` olduğunda `1`, aksi durumda `0` olan sıfır bayrağı.
* **Bellek (`bellek`):** Varsayılan olarak 32 hücrelik veri dizisi (`[0] * 32`).
* **Program (`program`):** `(komut, değer)` çiftlerinden oluşan komut listesi.

## Desteklenen Komutlar

| Komut | Açıklama | Bayrak / PC Etkisi |
| :--- | :--- | :--- |
| `LOAD addr` | `bellek[addr]` değerini `AC` içine yükler | `ZF` güncellenir, `PC` artar |
| `SET val` | `AC` yazmacına doğrudan sabit `val` değeri atar | `ZF` güncellenir, `PC` artar |
| `ADD addr` | `AC` değerine `bellek[addr]` değerini ekler | `ZF` güncellenir, `PC` artar |
| `SUB addr` | `AC` değerinden `bellek[addr]` değerini çıkarır | `ZF` güncellenir, `PC` artar |
| `STORE addr` | `AC` değerini `bellek[addr]` konumuna yazar | `PC` artar |
| `JMP target` | Koşulsuz olarak `PC` değerini `target` yapar | `PC` doğrudan `target` olur |
| `JZ target` | `ZF == 1` ise `PC` değerini `target` yapar | Koşul sağlanırsa atlar |
| `PRINT_ACC` | Mevcut `AC` ve `ZF` değerlerini ekrana yazdırır | `PC` artar |
| `HALT` | İşlemciyi durdurur (`calisiyor = False`) | Çalışma sona erer |

## Örnek Kullanım ve Çalışma Akışı

Örnek programda bellek adreslerindeki sayılar toplanır, sonuç `bellek[12]` adresine kaydedilir, ekrana yazdırılır ve ardından çıkarma işlemleriyle `AC` sıfıra indirilerek `JZ` üzerinden koşullu atlama test edilir:

```python
cpu = AccumulatorCPU()
cpu.bellek[10] = 5
cpu.bellek[11] = 3

ornek_program = [
    ("LOAD", 10),
    ("ADD", 11),
    ("STORE", 12),
    ("PRINT_ACC", 0),
    ("SUB", 10),
    ("SUB", 11),
    ("JZ", 8),
    ("HALT", 0),
    ("PRINT_ACC", 0),
    ("HALT", 0),
]

cpu.program_yukle(ornek_program)
cpu.calistir()
print("Bellek[12]:", cpu.bellek[12])
