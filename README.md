[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=22743791)
# Funktionen

In diesem Abschnitt werden wir uns mit Funktionen in Python beschäftigen. Funktionen helfen uns, unseren Code zu strukturieren und wiederverwendbar zu machen. Sie erlauben es uns, Aufgaben in kleinere, handhabbare Teile zu zerlegen und diese bei Bedarf mehrfach auszuführen.

## Aufgabe 1: Eine einfache Funktion definieren
Schreibe eine Funktion `greet`, die den Namen einer Person als Argument entgegennimmt und dann eine Begrüßung in der Form `"Hallo, <Name>!"` zurückgibt.

Beispiel:
```python
greet("Anna")  # sollte zurückgeben: "Hallo, Anna!"
```


## Aufgabe 2: Summe zweier Zahlen berechnen

Schreibe eine Funktion add, die zwei Zahlen als Argumente entgegennimmt und ihre Summe zurückgibt.
```python
add(3, 5)  # sollte zurückgeben: 8
```

## Aufgabe 3: Überprüfen, ob eine Zahl gerade ist

Schreibe eine Funktion is_even, die eine Zahl als Argument entgegennimmt und True zurückgibt, wenn die Zahl gerade ist, andernfalls False.

Beispiel:
```python
is_even(4)  # sollte zurückgeben: True
is_even(7)  # sollte zurückgeben: False
```

## Aufgabe 4: Den Mittelwert einer Liste berechnen

Schreibe eine Funktion calculate_average, die eine Liste von Zahlen als Argument entgegennimmt und den Mittelwert dieser Zahlen zurückgibt.

Beispiel:
```python
calculate_average([1, 2, 3, 4, 5])  # sollte zurückgeben: 3.0
```

## Aufgabe 5: Faktorial berechnen

Schreibe eine Funktion factorial, die eine positive Ganzzahl als Argument entgegennimmt und das Faktorial dieser Zahl berechnet. Das Faktorial einer Zahl n ist das Produkt aller positiven ganzen Zahlen kleiner oder gleich n.

Beispiel:
```python
factorial(5)  # sollte zurückgeben: 120 (weil 5*4*3*2*1 = 120)
```

## Aufgabe 6: Überprüfen, ob ein String ein Palindrom ist

Schreibe eine Funktion is_palindrome, die einen String als Argument entgegennimmt und True zurückgibt, wenn der String ein Palindrom ist, andernfalls False. Ein Palindrom ist ein Wort, das vorwärts und rückwärts gelesen gleich ist.

Beispiel:
```python
is_palindrome("radar")  # sollte zurückgeben: True
is_palindrome("python")  # sollte zurückgeben: False
```

## Aufgabe 7: Fibonacci-Folge berechnen

Schreibe eine Funktion fibonacci, die eine Zahl n als Argument entgegennimmt und die ersten n Zahlen der Fibonacci-Folge zurückgibt. Die Fibonacci-Folge beginnt mit 0 und 1, und jede folgende Zahl ist die Summe der beiden vorhergehenden.

Beispiel:
```python
fibonacci(5)  # sollte zurückgeben: [0, 1, 1, 2, 3]
```

## Aufgabe 8: Primzahlüberprüfung

Schreibe eine Funktion is_prime, die eine Zahl als Argument entgegennimmt und True zurückgibt, wenn die Zahl eine Primzahl ist, andernfalls False.

Beispiel:
```python
is_prime(11)  # sollte zurückgeben: True
is_prime(15)  # sollte zurückgeben: False
```

## Aufgabe 9: Größtes gemeinsames Vielfaches (GCD)

Schreibe eine Funktion gcd, die zwei Zahlen als Argumente entgegennimmt und das größte gemeinsame Vielfache (GCD) dieser Zahlen zurückgibt.

Beispiel:
```python
gcd(54, 24)  # sollte zurückgeben: 6
```

# Rekursion in Python

Erstellen Sie eine rekursive Funktion, die die Summe aller natürlichen Zahlen bis zu einer gegebenen Zahl berechnet. Die Funktion sollte eine positive ganze Zahl `n` als Eingabe nehmen und die Summe der Zahlen von 1 bis `n` zurückgeben.

## Aufgabe 10:

1. Schreiben Sie eine rekursive Funktion `sum_recursive(n)`, die die Summe aller natürlichen Zahlen von 1 bis `n` berechnet.
2. Testen Sie die Funktion mit verschiedenen Werten von `n` (z.B. 5, 10, 20).
3. Erklären Sie, wie die Rekursion in Ihrer Funktion funktioniert.

## Beispiel:

```python
>>> sum_recursive(5)
15  # 1 + 2 + 3 + 4 + 5 = 15

>>> sum_recursive(10)
55  # 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 + 9 + 10 = 55
```

# Listen

## Aufgabe 11: 

Schreiben Sie eine Funktion `filter_even_numbers(numbers)`, die eine Liste von Zahlen als Argument nimmt und eine neue Liste mit nur den geraden Zahlen zurückgibt. Verwenden Sie List Comprehension.

# Dictionaries

## Aufgabe 12: 

Schreiben Sie eine Funktion count_words(text), die einen Text als Argument nimmt und ein Dictionary zurückgibt, das die Anzahl der Vorkommen jedes Wortes im Text enthält. Ignorieren Sie dabei die Groß- und Kleinschreibung.

# Tuples

## Aufgabe 13: 

Schreiben Sie eine Funktion calculate_distance(point1, point2), die zwei Punkte im 2D-Raum als Tupel von Koordinaten annimmt und die euklidische Entfernung zwischen diesen Punkten berechnet und zurückgibt.