def type_t_temp_to_voltage(temp_c: float) -> float:
    """
    Converts Temperature (°C) to EMF (mV) for a Type T Thermocouple.
    Valid range: 0°C to 400°C (NIST ITS-90).
    """
    if not (0.0 <= temp_c <= 400.0):
        raise ValueError("Temperature out of valid positive range (0°C to 400°C).")

    # Evaluated via Horner's scheme from c8 down to c0 (c0 = 0)
    return temp_c * (
        3.8748106364e-2 + temp_c * (
            3.3292227880e-5 + temp_c * (
                2.0618243404e-7 + temp_c * (
                    -2.1882256846e-9 + temp_c * (
                        1.0996880928e-11 + temp_c * (
                            -3.0815758772e-14 + temp_c * (
                                4.5479135290e-17 + temp_c * -2.7512901673e-20
                            )
                        )
                    )
                )
            )
        )
    )


def type_t_voltage_to_temp(voltage_mv: float) -> float:
    """
    Converts EMF (mV) to Temperature (°C) for a Type T Thermocouple.
    Valid range: 0.0 mV to 20.872 mV (0°C to 400°C).
    """
    if not (0.0 <= voltage_mv <= 20.872):
        raise ValueError("Voltage out of valid positive range (0.0 mV to 20.872 mV).")

    # Evaluated via Horner's scheme from d6 down to d0 (d0 = 0, d7 = 0)
    return voltage_mv * (
        25.92800 + voltage_mv * (
            -0.7602961 + voltage_mv * (
                0.04637791 + voltage_mv * (
                    -0.002165394 + voltage_mv * (
                        0.00006048144 + voltage_mv * -0.0000007293422
                    )
                )
            )
        )
    )

def main():
    return None

if __name__ == "__main__":
    main()
