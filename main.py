import timeit


# --- Алгоритм Боєра-Мура ---
def boyer_moore(text, pattern):
    m = len(pattern)
    n = len(text)
    if m == 0:
        return 0
    bad_char = {pattern[i]: i for i in range(m)}
    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        else:
            s += max(1, j - bad_char.get(text[s + j], -1))
    return -1


# --- Алгоритм Кнута-Морріса-Пратта ---
def kmp_search(text, pattern):
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    pi = [0] * m
    j = 0
    for i in range(1, m):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    j = 0
    for i in range(n):
        while j > 0 and text[i] != pattern[j]:
            j = pi[j - 1]
        if text[i] == pattern[j]:
            j += 1
        if j == m:
            return i - m + 1
    return -1


# --- Алгоритм Рабіна-Карпа ---
def rabin_karp(text, pattern, d=256, q=101):
    n, m = len(text), len(pattern)
    if m == 0:
        return 0
    h, p, t = pow(d, m - 1) % q, 0, 0
    for i in range(m):
        p = (d * p + ord(pattern[i])) % q
        t = (d * t + ord(text[i])) % q
    for i in range(n - m + 1):
        if p == t:
            if text[i : i + m] == pattern:
                return i
        if i < n - m:
            t = (d * (t - ord(text[i]) * h) + ord(text[i + m])) % q
            if t < 0:
                t += q
    return -1


def get_data(file_path):
    try:
        # Пробуємо стандартний UTF-8
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except UnicodeDecodeError:
        # Якщо не вийшло, пробуємо Windows-1251
        with open(file_path, "r", encoding="cp1251") as f:
            return f.read()


def benchmark():
    # Завантажуємо дані з файлів
    texts = {"Стаття 1": get_data("text1.txt"), "Стаття 2": get_data("text2.txt")}

    # Вибрані підрядки
    patterns = {
        "Стаття 1": ("фундаментальними знаннями", "Іван їде на ровері"),
        "Стаття 2": ("Графові бази даних", "Михайло грає в теніс"),
    }

    for title, text in texts.items():
        # ЯКЩО ФАЙЛ НЕ ЗАВАНТАЖИВСЯ, ПРОПУСКАЄМО ЦЮ СТАТТЮ
        if text is None:
            print(f"\n--- {title} пропущено (файл не знайдено або порожній) ---")
            continue

        exist_p, fake_p = patterns[title]
        print(f"\nТестування: {title}")

        for p_type, p_val in [("Існуючий", exist_p), ("Вигаданий", fake_p)]:
            print(f"  Тип пошуку: {p_type}")
            for name, func in [
                ("Boyer-Moore", boyer_moore),
                ("KMP", kmp_search),
                ("Rabin-Karp", rabin_karp),
            ]:
                t = timeit.timeit(lambda: func(text, p_val), number=100)
                print(f"    {name:<12}: {t:.5f} сек")


if __name__ == "__main__":
    benchmark()
