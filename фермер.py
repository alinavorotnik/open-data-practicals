import sys




class Animal:
  """Базовый класс для всех животных."""

  def __init__(self, name, price, feed_cost, product_name, product_price):
    self.name = name
    self.price = price
    self.feed_cost = feed_cost
    self.product_name = product_name
    self.product_price = product_price
    self.age_days = 0  # Дней с момента покупки
    self.is_adult = False  # Стадия взросления
    self.is_fed = False  # Покормлено ли сегодня
    self.has_product = False  # Готова ли продукция

  def grow_and_reset(self):
    """Смена дня для животного."""
    self.age_days += 1
    if self.age_days >= 2:  # Взрослеет за 2 дня
      self.is_adult = True

    if self.is_fed and self.is_adult:
      self.has_product = True
    self.is_fed = False  # Сброс сытости на новый день

  def feed(self):
    if not self.is_fed:
      self.is_fed = True
      return True
    return False


class Chicken(Animal):

  def __init__(self):
    super().__init__(
        name="Курица",
        price=50,
        feed_cost=5,
        product_name="Яйцо",
        product_price=15,
    )


class Cow(Animal):

  def __init__(self):
    super().__init__(
        name="Корова",
        price=200,
        feed_cost=20,
        product_name="Молоко",
        product_price=60,
    )


class Sheep(Animal):

  def __init__(self):
    super().__init__(
        name="Овца",
        price=150,
        feed_cost=15,
        product_name="Шерсть",
        product_price=45,
    )


class Crop:
  """Базовый класс для всех растений."""

  def __init__(self, name, seed_price, crop_price, growth_time):
    self.name = name
    self.seed_price = seed_price
    self.crop_price = crop_price
    self.growth_time = growth_time  # Всего дней для созревания
    self.current_growth = 0  # Текущие дни роста
    self.is_watered = False  # Полито ли сегодня
    self.is_ripe = False  # Стадия созревания

  def grow_and_reset(self):
    """Смена дня для растения."""
    if self.is_watered and not self.is_ripe:
      self.current_growth += 1
      if self.current_growth >= self.growth_time:
        self.is_ripe = True
    self.is_watered = False  # Нужен полив каждый день


class Wheat(Crop):

  def __init__(self):
    super().__init__(
        name="Пшеница", seed_price=10, crop_price=30, growth_time=2
    )


class Corn(Crop):

  def __init__(self):
    super().__init__(
        name="Кукуруза", seed_price=25, crop_price=70, growth_time=3
    )


class Potato(Crop):

  def __init__(self):
    super().__init__(
        name="Картошка", seed_price=15, crop_price=45, growth_time=2
    )


# ==========================================
# 2. КЛАСС ФЕРМЫ И ЛОГИКА ИГРЫ
# ==========================================


class Farm:

  def __init__(self):
    # Начальное состояние
    self.money = 100
    self.max_fields = 5
    self.max_animals = 3
    self.day = 1
    self.actions_left = 3  # 3 действия до наступления ночи

    # Начальные ресурсы
    self.fields = [Wheat(), Wheat()]  # 2 саженца пшеницы
    self.animals = [Chicken()]  # 1 курица
    self.inventory = {}  # Склад продукции (название: количество)

  def add_to_inventory(self, item_name, count=1):
    self.inventory[item_name] = self.inventory.get(item_name, 0) + count

  def spend_action(self):
    """Каждое действие приближает ночь."""
    self.actions_left -= 1
    print(f"\n[!] Действие выполнено. Осталось действий до ночи: {self.actions_left}")
    if self.actions_left <= 0:
      self.next_day()

  def next_day(self):
    print("\n" + "=" * 40)
    print(f"НАСТУПИЛА НОЧЬ... Наступает день {self.day + 1}!")
    print("=" * 40)

    self.day += 1
    self.actions_left = 3

    # Обновляем состояние растений и животных
    for crop in self.fields:
      crop.grow_and_reset()
    for animal in self.animals:
      animal.grow_and_reset()


# ==========================================
# 3. ИНТЕРФЕЙС И ВЗАИМОДЕЙСТВИЕ
# ==========================================


class Game:

  def __init__(self):
    self.farm = Farm()

  def print_status(self):
    print("\n" + "=" * 50)
    print(
        f" ДЕНЬ {self.farm.day} | Действий до ночи: {self.farm.actions_left} | Баланс: {self.farm.money} монет"
    )
    print(
        f" Места под растения: {len(self.farm.fields)}/{self.farm.max_fields} | Места под животных: {len(self.farm.animals)}/{self.farm.max_animals}"
    )

    # Статус полей
    print("\n ПОЛЯ:")
    if not self.farm.fields:
      print("  (пусто)")
    for i, crop in enumerate(self.farm.fields, 1):
      status = (
          "Созрело!"
          if crop.is_ripe
          else ("Полито" if crop.is_watered else "Требует полива")
      )
      print(
          f"  {i}. {crop.name} (Рост: {crop.current_growth}/{crop.growth_time} дн.) — [{status}]"
      )

    # Статус животных
    print("\n ЖИВОТНЫЕ:")
    if not self.farm.animals:
      print("  (пусто)")
    for i, animal in enumerate(self.farm.animals, 1):
      age_status = "Взрослое" if animal.is_adult else "Растет"
      fed_status = "Сыто" if animal.is_fed else "Голодно"
      prod_status = (
          f" | Есть {animal.product_name}" if animal.has_product else ""
      )
      print(
          f"  {i}. {animal.name} ({age_status}) — [{fed_status}]{prod_status}"
      )

    # Инвентарь
    print("\n СКЛАД УРОЖАЯ И ПРОДУКТОВ:")
    if not self.farm.inventory:
      print("  (пусто)")
    for item, count in self.farm.inventory.items():
      print(f"  - {item}: {count} шт.")
    print("=" * 50)

  def run(self):
    print("ДОБРО ПОЖАЛОВАТЬ В «СИМУЛЯТОР ФЕРМЕРА»!")
    print("Цель игры: развивать ферму и заработать 100 000 монет.")

    while True:
      # Проверка победы
      if self.farm.money >= 100000:
        print("\n ПОЗДРАВЛЯЕМ! Вы заработали 100 000 монет и стали лучшим фермером!")
        break

      self.print_status()
      print("\nВыберите действие:")
      print("1. Полить растения")
      print("2. Собрать урожай")
      print("3. Покормить животных")
      print("4. Собрать продукты с животных")
      print("5. Магазин (Покупка семян и животных)")
      print("6. Продать урожай и продукты")
      print("7. Улучшить ферму (расширение)")
      print("8. Лечь спать (пропустить день)")
      print("0. Выход из игры")

      choice = input("\nВведите номер действия: ").strip()

      if choice == "1":
        self.water_crops()
      elif choice == "2":
        self.harvest_crops()
      elif choice == "3":
        self.feed_animals()
      elif choice == "4":
        self.collect_products()
      elif choice == "5":
        self.shop()
      elif choice == "6":
        self.sell_goods()
      elif choice == "7":
        self.upgrade_farm()
      elif choice == "8":
        print("\nФермер отправился спать...")
        self.farm.next_day()
      elif choice == "0":
        print("Спасибо за игру!")
        sys.exit()
      else:
        print("\n Неверный ввод, попробуйте снова.")

  # --- ИГРОВЫЕ ДЕЙСТВИЯ ---

  def water_crops(self):
    unwatered = [c for c in self.farm.fields if not c.is_watered and not c.is_ripe]
    if not unwatered:
      print("\nВсе растения уже политы или готовы к сбору!")
      return

    for crop in unwatered:
      crop.is_watered = True
    print(f"\n Вы полили все грядки ({len(unwatered)} шт.)!")
    self.farm.spend_action()

  def harvest_crops(self):
    ripe_crops = [c for c in self.farm.fields if c.is_ripe]
    if not ripe_crops:
      print("\nНет созревших растений для сбора!")
      return

    for crop in ripe_crops:
      self.farm.add_to_inventory(crop.name)
      self.farm.fields.remove(crop)

    print(f"\n Вы собрали урожай в количестве {len(ripe_crops)} шт.!")
    self.farm.spend_action()

  def feed_animals(self):
    hungry = [a for a in self.farm.animals if not a.is_fed]
    if not hungry:
      print("\nВсе животные уже сыты!")
      return

    total_cost = sum(a.feed_cost for a in hungry)
    if self.farm.money < total_cost:
      print(f"\nНедостаточно денег для корма! Нужно {total_cost} монет.")
      return

    self.farm.money -= total_cost
    for animal in hungry:
      animal.feed()

    print(f"\n Вы покормили всех животных за {total_cost} монет!")
    self.farm.spend_action()

  def collect_products(self):
    ready = [a for a in self.farm.animals if a.has_product]
    if not ready:
      print("\nНет животных с готовой продукцией!")
      return

    for animal in ready:
      self.farm.add_to_inventory(animal.product_name)
      animal.has_product = False

    print(f"\n Вы собрали продукты у {len(ready)} животных!")
    self.farm.spend_action()

  def shop(self):
    print("\n--- МАГАЗИН ---")
    print("Семена:")
    print("1. Пшеница (10 монет)")
    print("2. Кукуруза (25 монет)")
    print("3. Картошка (15 монет)")
    print("Животные:")
    print("4. Курица (50 монет)")
    print("5. Корова (200 монет)")
    print("6. Овца (150 монет)")
    print("0. Назад")

    sub_choice = input("Выберите товар: ").strip()
    
    if sub_choice == "1" and self.buy_crop(Wheat): pass
    elif sub_choice == "2" and self.buy_crop(Corn): pass
    elif sub_choice == "3" and self.buy_crop(Potato): pass
    elif sub_choice == "4" and self.buy_animal(Chicken): pass
    elif sub_choice == "5" and self.buy_animal(Cow): pass
    elif sub_choice == "6" and self.buy_animal(Sheep): pass

  def buy_crop(self, crop_cls):
    temp_crop = crop_cls()
    if len(self.farm.fields) >= self.farm.max_fields:
      print("\nНет свободных полей!")
      return False
    if self.farm.money < temp_crop.seed_price:
      print("\nНедостаточно денег!")
      return False

    self.farm.money -= temp_crop.seed_price
    self.farm.fields.append(temp_crop)
    print(f"\n Вы посадили {temp_crop.name}!")
    self.farm.spend_action()
    return True

  def buy_animal(self, animal_cls):
    temp_animal = animal_cls()
    if len(self.farm.animals) >= self.farm.max_animals:
      print("\nНет свободных мест для животных!")
      return False
    if self.farm.money < temp_animal.price:
      print("\nНедостаточно денег!")
      return False

    self.farm.money -= temp_animal.price
    self.farm.animals.append(temp_animal)
    print(f"\n Вы купили {temp_animal.name}!")
    self.farm.spend_action()
    return True

  def sell_goods(self):
    if not self.farm.inventory:
      print("\nНа складе ничего нет!")
      return

    # Цены реализации
    prices = {
        "Пшеница": 30,
        "Кукуруза": 70,
        "Картошка": 45,
        "Яйцо": 15,
        "Молоко": 60,
        "Шерсть": 45,
    }

    total_earned = 0
    for item, count in list(self.farm.inventory.items()):
      price = prices.get(item, 10)
      earned = price * count
      total_earned += earned

    self.farm.inventory.clear()
    self.farm.money += total_earned
    print(f"\n Вы продали весь склад и заработали {total_earned} монет!")
    self.farm.spend_action()

  def upgrade_farm(self):
    print("\n--- УЛУЧШЕНИЕ ФЕРМЫ ---")
    print(f"1. Добавить 2 поля под растения (Цена: 100 монет)")
    print(f"2. Добавить 2 места под животных (Цена: 150 монет)")
    print("0. Назад")

    choice = input("Выберите улучшение: ").strip()
    if choice == "1":
      if self.farm.money >= 100:
        self.farm.money -= 100
        self.farm.max_fields += 2
        print("\n Вы расширили поля!")
        self.farm.spend_action()
      else:
        print("\nНедостаточно денег!")
    elif choice == "2":
      if self.farm.money >= 150:
        self.farm.money -= 150
        self.farm.max_animals += 2
        print("\n Вы расширили загон для животных!")
        self.farm.spend_action()
      else:
        print("\nНедостаточно денег!")


# Запуск игры
if __name__ == "__main__":
  game = Game()
  game.run()