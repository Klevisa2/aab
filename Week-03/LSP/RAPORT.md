# LSP - Java Advanced

## 1. Kontrata e pageses

Ofruesi i pageses duhet te pranoje cdo shume pozitive ne cent dhe te refuzoje zero ose shuma negative.

Card dhe Voucher duhet te respektojne te njejten kontrate.

## 2. Implementimi

U krijua klasa baze PaymentMethod me metoden pay dhe validimin e shumes.

Card dhe Voucher implementojne te njejten kontrate. Te dyja pranojne shuma pozitive dhe refuzojne shuma jo pozitive me ValueError.

Kjo lejon qe Card dhe Voucher te zevendesojne njera-tjetren pa ndryshuar ReservationService.

## 3. Rezultati i ekzekutimit

Student1 rezervoi me sukses vendin e fundit ne kursin Java Advanced.

Student2 mori statusin FULL.

Ne kursin e ri per bursen, pagesa me Voucher u pranua.

## 4. Testet

Komanda: python -m unittest -v test_lsp.py

Ran 6 tests

OK

Te gjashta testet perfunduan me sukses.

## 5. Rastet kufitare

U testuan pagesat me vlere zero dhe negative per te dy ofruesit. Te gjitha u refuzuan me ValueError.

## 6. Shënim mbi materialin fillestar

Implementimi dhe testet e ketij projekti u krijuan sipas pershkrimit te detyres. Materiali origjinal PARA dhe testet fillestare nuk ishin te disponueshme, prandaj nuk mund te dokumentohet nje ekzekutim real para korrigjimit ose identifikimi i dy shkeljeve ne kodin fillestar.

## 7. Perfundimi

Implementimi demonstron Liskov Substitution Principle (LSP), sepse Card dhe Voucher respektojne te njejten kontrate dhe mund te perdoren ne menyre te zevendesueshme.
