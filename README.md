# Python Homework

У репозиторії є два окремі Python-файли з домашніми завданнями.

## Matplotlib

Файл:

```bash
main.py
```

Містить 6 завдань з побудови графіків у Matplotlib.

## Polynomial Regression and Regularization

Файл:

```bash
polynomial_regression_homework.py
```

Містить 4 завдання:

- поліноміальна регресія для ознаки `MedInc`;
- порівняння ступенів полінома 1, 2 і 3;
- порівняння `LinearRegression` та `Lasso(alpha=0.1)`;
- порівняння `LinearRegression` та `Ridge(alpha=1.0)`.

## Запуск

Створіть віртуальне середовище та встановіть залежності:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Запуск нового домашнього завдання:

```bash
python polynomial_regression_homework.py
```
