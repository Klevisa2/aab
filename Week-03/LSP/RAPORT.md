# LSP - Java Advanced

## 1. Kontrata e pageses

Ofruesi i pageses duhet te pranoje cdo shume pozitive ne cent dhe te refuzoje zero ose shuma negative.

Card dhe Voucher duhet te respektojne te njejten kontrate.

## 2. Implementimi i korrigjuar

PaymentMethod percakton kontraten e perbashket pay dhe validimin e shumes.

Card dhe Voucher implementojne te njejten kontrate. Te dyja pranojne shuma pozitive dhe hedhin ValueError per shuma zero ose negative.

ReservationService perdor abstraksionin PaymentMethod, ndaj mund te punoje me Card ose Voucher pa ndryshuar logjiken e rezervimit.

## 3. Rezultati pas korrigjimit

Student1 rezervon me sukses vendin e fundit me Card.

Student2 merr statusin FULL kur kerkon te njejtin vend.

Ne kursin e ri per bursen, Student2 rezervon me sukses me Voucher.

## 4. Testet

Komanda: python -m unittest discover -s . -p "test_*.py" -v

Shtate teste kontrollojne:
- Pranimin e pagesave pozitive nga Card dhe Voucher.
- Refuzimin e vlerave zero dhe negative.
- Rezervimin e vendit te fundit.
- Statusin FULL per Student2.
- Rezervimin e bursave me Voucher.
- Rastin kufitar prej 1 cent.

## 5. Rasti shtese kufitar

Vlera 1 cent eshte shuma me e vogel pozitive e testuar. Te dy metodat e pageses duhet ta pranojne.

## 6. Dalja para korrigjimit

Kodi fillestar i PARA dhe testet origjinale nuk ishin te disponueshme. Per kete arsye nuk mund te paraqitet nje dalje autentike para korrigjimit ose te identifikohen dy hyrjet origjinale SHKELJE. Nuk jane shpikur rezultate per kodin qe nuk kemi.

## 7. Perfundimi

Implementimi i korrigjuar demonstron Liskov Substitution Principle. Card dhe Voucher mund te zevendesojne njera-tjetren, duke respektuar te njejten kontrate per shumat pozitive, zero dhe negative.
