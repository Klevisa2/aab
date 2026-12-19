# ISP - Java Advanced

## 1. Problemi

Nje nderfaqe e vetme me funksione studentore dhe administrative do t'i detyronte studentet te implementonin metoda qe nuk u nevojiten.

## 2. Zgjidhja

Nderfaqet u ndane ne StudentView dhe AdminView.

StudentOnly implementon vetem StudentView. StudentWithAdminAccess implementon te dyja nderfaqet.

StudentScreen kerkon StudentView, ndersa AdminScreen kerkon AdminView. Kur AdminScreen merr nje objekt StudentOnly, demonstrimi kap perjashtimin e qellimshem TypeError.

## 3. Rezervimi dhe pagesa

Student1 paguan 9000 cent dhe rezervon vendin e fundit ne Java Advanced.

Student2 merr statusin FULL.

Pagesat, rezervimet dhe njoftimet regjistrohen ne memorie.

## 4. Rezultati i ekzekutimit

Ekrani studentor kthen TEST.

Kur StudentOnly i jepet AdminScreen, shfaqet perjashtimi i pritshem:

AdminScreen requires an AdminView object

StudentWithAdminAccess mund te perdoret me sukses nga AdminScreen.

## 5. Testet

Komanda: python -m unittest -v test_isp.py

Ran 7 tests

OK

Te shtata testet perfunduan me sukses.

## 6. Perfundimi

Implementimi demonstron Interface Segregation Principle (ISP), sepse klasat implementojne vetem nderfaqet dhe metodat qe u nevojiten.
