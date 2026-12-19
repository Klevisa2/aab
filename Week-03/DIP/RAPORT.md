# DIP - Java Advanced

## 1. Problemi

ReservationService ishte i lidhur me krijimin e nje ofruesi konkret te pageses. Kjo e bente te veshtire simulimin e nje refuzimi pagese.

## 2. Zgjidhja

Ofruesi i pageses injektohet ne konstruktorin e ReservationService.

Sherbimi varet nga abstraksioni PaymentProvider dhe jo nga nje implementim konkret.

U krijuan dy implementime:
- AcceptingPaymentProvider: pranon pagesa pozitive.
- DecliningPaymentProvider: refuzon pagesa pozitive.

## 3. Rezultati i ekzekutimit

Ne skenarin normal:
- Student1 pagoi 9000 cent dhe rezervoi vendin e fundit.
- Student2 mori statusin FULL.
- U regjistrua nje pagese dhe nje njoftim.

Ne skenarin e refuzimit:
- Pagesa e vlefshme prej 9000 cent u refuzua.
- Rezervimi nuk u konfirmua.
- Vendi mbeti i lire.
- Nuk u regjistrua pagese.

## 4. Testet

Komanda: python -m unittest -v test_dip.py

Ran 4 tests

OK

Te katerta testet perfunduan me sukses.

## 5. Perfundimi

Implementimi demonstron Dependency Inversion Principle (DIP), sepse ReservationService varet nga abstraksioni PaymentProvider. Ofruesi mund te zevendesohet pa ndryshuar logjiken e sherbimit.
