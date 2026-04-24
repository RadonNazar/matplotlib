import ssl

import certifi
import pandas as pd
from sklearn.datasets import fetch_california_housing
from sklearn.linear_model import Lasso, LinearRegression, Ridge
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler


def print_section(title):
    print('\n' + '=' * 80)
    print(title)
    print('=' * 80)


def load_housing_data():
    ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())
    housing = fetch_california_housing(as_frame=True)
    data = housing.frame
    target = housing.target
    return data, target


def count_nonzero_coefficients(model):
    coefficients = model.named_steps['model'].coef_
    return int((abs(coefficients) > 1e-10).sum())


def task_1(data, target):
    print_section('Завдання 1. Поліноміальна регресія для однієї ознаки')

    x = data[['MedInc']]
    y = target

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )

    model = Pipeline([
        ('poly', PolynomialFeatures(degree=2, include_bias=False)),
        ('model', LinearRegression()),
    ])
    model.fit(x_train, y_train)

    test_predictions = model.predict(x_test)
    test_r2 = r2_score(y_test, test_predictions)

    print('Ознака: MedInc')
    print('Ступінь полінома: 2')
    print(f'R² на тестовій вибірці: {test_r2:.4f}')


def task_2(data, target):
    print_section('Завдання 2. Вплив ступеня полінома на якість моделі')

    x = data[['MedInc']]
    y = target

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )

    rows = []

    for degree in [1, 2, 3]:
        model = Pipeline([
            ('poly', PolynomialFeatures(degree=degree, include_bias=False)),
            ('model', LinearRegression()),
        ])
        model.fit(x_train, y_train)

        train_r2 = r2_score(y_train, model.predict(x_train))
        test_r2 = r2_score(y_test, model.predict(x_test))

        rows.append({
            'Ступінь полінома': degree,
            'R² train': round(train_r2, 4),
            'Test R²': round(test_r2, 4),
        })

    results = pd.DataFrame(rows)
    print(results.to_string(index=False))


def task_3(data, target):
    print_section('Завдання 3. Lasso-регуляризація')

    features = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms']
    x = data[features]
    y = target

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )

    linear_model = Pipeline([
        ('scaler', StandardScaler()),
        ('model', LinearRegression()),
    ])
    lasso_model = Pipeline([
        ('scaler', StandardScaler()),
        ('model', Lasso(alpha=0.1, max_iter=10000)),
    ])

    linear_model.fit(x_train, y_train)
    lasso_model.fit(x_train, y_train)

    linear_test_r2 = r2_score(y_test, linear_model.predict(x_test))
    lasso_test_r2 = r2_score(y_test, lasso_model.predict(x_test))

    linear_coefficients = linear_model.named_steps['model'].coef_
    lasso_coefficients = lasso_model.named_steps['model'].coef_
    zero_lasso_coefficients = int((abs(lasso_coefficients) <= 1e-10).sum())

    comparison = pd.DataFrame({
        'Ознака': features,
        'LinearRegression коеф.': linear_coefficients.round(4),
        'Lasso коеф.': lasso_coefficients.round(4),
    })

    print('R² на тестовій вибірці:')
    print(f'LinearRegression: {linear_test_r2:.4f}')
    print(f'Lasso(alpha=0.1): {lasso_test_r2:.4f}')
    print('\nПорівняння коефіцієнтів:')
    print(comparison.to_string(index=False))
    print(f'\nКількість коефіцієнтів, які стали рівними 0 у Lasso: {zero_lasso_coefficients}')


def task_4(data, target):
    print_section('Завдання 4. Ridge-регуляризація')

    features = ['MedInc', 'HouseAge', 'AveRooms', 'AveBedrms']
    x = data[features]
    y = target

    x_train, x_test, y_train, y_test = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
    )

    models = {
        'LinearRegression': Pipeline([
            ('scaler', StandardScaler()),
            ('model', LinearRegression()),
        ]),
        'Ridge(alpha=1.0)': Pipeline([
            ('scaler', StandardScaler()),
            ('model', Ridge(alpha=1.0)),
        ]),
    }

    rows = []

    for name, model in models.items():
        model.fit(x_train, y_train)
        test_r2 = r2_score(y_test, model.predict(x_test))
        rows.append({
            'Модель': name,
            'Test R²': round(test_r2, 4),
            'Кількість ненульових коеф.': count_nonzero_coefficients(model),
        })

    results = pd.DataFrame(rows)
    print(results.to_string(index=False))


def main():
    data, target = load_housing_data()

    task_1(data, target)
    task_2(data, target)
    task_3(data, target)
    task_4(data, target)


if __name__ == '__main__':
    main()
