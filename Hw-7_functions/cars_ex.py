def build_cars_info(manufacturer, model, **car_info):
    """Build a dictionary containing information about cars."""

    car_info['manufacturer'] = manufacturer
    car_info['model'] = model
    return car_info

cars = build_cars_info('toyota', 'camry', color='black', year=2020, price=300_000)
print (cars)