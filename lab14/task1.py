def temperature_state(t):
    if isinstance(t, bool) or not isinstance(t, (int, float)):
        raise TypeError("Температура мәні сан (int немесе float) болуы керек!")
    if t < 0:
        return "суық"
    elif t <= 25:
        return "қалыпты"
    else:
        return "ыстық"
