# DIP - Java Advanced

## 1. Problemi

Kur ReservationService krijon vete nje ofrues konkret te pageses, nuk mund te zevendesohet lehtesisht ofruesi me nje implementim qe refuzon nje pagese te vlefshme. Kjo e ben te veshtire simulimin dhe testimin e refuzimit.

## 2. Zgjidhja

Ofruesi injektohet ne konstruktorin e ReservationService.

Sherbimi varet nga abstraksioni PaymentProvider dhe jo nga nje implementim konkret.

U krijuan dy implementime:
- AcceptingPaymentProvider pranon pagesa pozitive.
- DecliningPaymentProvider refuzon pagesa pozitive.

## 3. Rezultati i ekzekutimit

Ne skenarin normal:
- Student1 paguan 9000 cent dhe rezervon vendin e fundit.
- Student2 merr statusin FULL.
- Pagesa dhe njoftimi regjistrohen ne memorie.

Ne skenarin e refuzimit:
- Pagesa e vlefshme prej 9000 cent refuzohet.
- Rezervimi nuk konfirmohet.
- Vendi mbetet i lire.
- Nuk regjistrohet pagese.

## 4. Testet

Komanda: python -m unittest discover -s . -p "test_*.py" -v

Kater teste kontrollojne rezervimin normal, statusin FULL, refuzimin e nje pagese te vlefshme dhe refuzimin e shumes zero.

## 5. Perfundimi

Implementimi demonstron Dependency Inversion Principle. ReservationService varet nga abstraksioni PaymentProvider dhe ofruesi mund te zevendesohet pa ndryshuar logjiken e sherbimit.
