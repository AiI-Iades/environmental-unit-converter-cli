def convert_environmental_units(unit_from, unit_to, value):
    # Conversion logic for environmental units
    if unit_from == 'CO2_tons' and unit_to == 'CO2_kg':
        return f'{value * 1000:.2f} kg'
    elif unit_from == 'PM2_5_mu_g_m3' and unit_to == 'PM2_5_ppm':
        return f'{value / 10:.2f} ppm'
    else:
        return 'Unsupported environmental unit conversion'

if __name__ == '__main__':
    print(convert_environmental_units(input('From unit: ').lower(), input('To unit: ').lower(), float(input('Value: '))))