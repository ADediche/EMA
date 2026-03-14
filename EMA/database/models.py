import os
import random

from django.db import models
from django.db.models import TextField

from .validators import name_validator, phone_validator


def create_path_file(directory: str, name: str = None, filename: str = None, extension: str = None) -> str:
    """
    This function return a path to create a file

    Args:
        name (str): file name.
        directory (str): path to the directory where the file will be saved.
        filename (str): file name if it was uploaded.
        extension (str): file extension if file was not uploaded or need to change it.

    Returns:
        str: path to the created file
    """
    if name is None:
        name = "".join(random.choices("abcdefghijklmnopqrstuvwxyz0123456789", k=8))

    if extension is None:
        extension = str(filename).split('.')[-1]

    filename = name + '.' + extension
    path = os.path.join(directory, filename)
    return path


class Address(models.Model):
    class District(models.TextChoices):
        CENTRAL = "CE", "Центральный"
        NORTHWEST = "NO", "Северо-западный"
        SOUTHERN = "SO", "Южный"
        VOLGA_REGION = "VR", "Приволжский"
        URAL = "UR", "Уральский"
        SIBERIAN = "SI", "Сибирский"
        FAR_EASTERN = "FE", "Дальневосточный"
        NORTH_CAUCASIAN = "NC", "Северокавказский"

    class Region(models.TextChoices):
        ADYGEYA = "ADY", "Республика Адыгея"
        ALTAI = "ALT","Республика Алтай"
        BASHKORTOSTAN = "BAS","Республика Башкортостан"
        BURYATIA = "BUR","Республика Бурятия"
        DAGESTAN = "DAG","Республика Дагестан"
        DONETSK = "DON","Донецкая народная Республика"
        INGUSHETIA = "ING", "Республика Ингушетия"
        KABARDINO_BALKARIAN = "KAB", "Кабардино-Балкарская Республика"
        KALMYKIA = "KLM", "Республика Калмыкия"
        KARACHAY_CIRCASSIAN = "KAR", "Карачаева-Черкесская Республика"
        KARELIA = "KRE", "Республика Карелия"
        KOMI = "KOM", "Республика Коми"
        CRIMEA = "CRI", "Республика Крым"
        LUGANSK = "LUG", "Луганская Народная Республика"
        MARI_EL = "MER", "Республика Марий Эл"
        MORDOVIA = "MOR", "Республика Мордовия"
        YAKUTIA = "YAK", "Якутия"
        NORTH_OSSETIA = "NOR", "Республика Северная Осетия"
        TATARSTAN = "TAT", "Республика Татарстан"
        TYVA = "TYV", "Республика Тыва"
        UDMURT = "UDM", "Удмуртская Республика"
        KHAKASSIA = "HAK", "Республика Хакасия"
        CHECHEN = "CEC", "Чеченская Республика"
        CHUVASHIA = "CHU", "Чувашская Республика"
        ALTAISKIY_KRAY = "ALK", "Алтайский край"
        ZABAIKAL = "ZAB", "Забайкальский край"
        KAMCHATKA = "KAM", "Камчатский край"
        KRASNODAR = "KRA", "Краснодарский край"
        KRASNOYARSK = "KRY", "Красноярский край"
        PERM = "PER", "Пермский край"
        PRIMORSKY = "PRI", "Приморский край"
        STAVROPOL = "STA", "Ставропольский край"
        KHABAROVSK = "KHA", "Хабаровский край"
        AMUR = "AMU", "Амурская область"
        ARKHANGELSK = "ARK", "Архангельская область"
        ASTRAKHAN = "AST", "Астраханская область"
        BELGOROD = "BEL", "Белгородская область"
        BRYANSK = "BRY", "Брянская область"
        VLADIMIR = "VLA", "Владимирская область"
        VOLGOGRAD = "VOL", "Волгоградская область"
        VOLOGDA = "VOG", "Вологодская область"
        VORONEZH = "VOR", "Воронежская область"
        ZAPOROZHYE = "ZAP", "Запорожская область"
        IVANOVO = "IVA", "Ивановская область"
        IRKUTSK = "IRK", "Иркутская область"
        KALININGRAD = "KLI", "Калининградская область"
        KALUGA = "KAL", "Калужская область"
        KEMEROVO = "KEM", "Кемеровская область"
        KIROV = "KIR", "Кировская область"
        KOSTROMA = "KOS", "Костромская область"
        KURGAN = "KUR", "Курганская область"
        KURSK = "KRS", "Курская область"
        LENINGRAD = "LEN", "Ленинградская область"
        LIPETSK = "LIP", "Липецкая область"
        MAGADAN = "MAG", "Магаданская область"
        MOSCOW = "MOO", "Московская область"
        MURMANSK = "MUR", "Мурманская область"
        NIZHNY_NOVGOROD = "NIN", "Нижегородская область"
        NOVGOROD = "NOV", "Новгородская область"
        NOVOSIBIRSK = "NOS", "Новосибирская область"
        OMSK = "OMS", "Омская область"
        ORENBURG = "ORE", "Оренбургская область"
        ORYOL = "ORY", "Орловская область"
        PENZA = "PEN", "Пензенская область"
        PSKOV = "PSK", "Псковская область"
        ROSTOV = "ROS", "Ростовская область"
        RYAZAN = "RYA", "Рязанская область"
        SAMARA = "SAM", "Самарская область"
        SARATOV = "SAR", "Саратовская область"
        SAKHALIN = "SAK", "Сахалинская область"
        SVERDLOVSK = "SVE", "Свердловская область"
        SMOLENSK = "SMO", "Смоленская область"
        TAMBOV = "TAB", "Тамбовская область"
        TVER = "TVE", "Тверская область"
        TOMSK = "TOM", "Томская область"
        TULA = "TUL", "Тульская область"
        TYUMEN = "TYU", "Тюменская область"
        ULYANOVSK = "ULY", "Ульяновская область"
        KHERSON = "KHE", "Херсонская область"
        CHELYABINSK = "CHE", "Челябинская область"
        YAROSLAVL = "YAR", "Ярославская область"
        MOSCOW_SITY = "MOS", "город Москва"
        ST_PETERSBURG = "SPE", "город Санкт-Петербург"
        SEVASTOPOL = "SEV", "город Севастополь"
        JEWISH = "JEW", "Еврейская автономная область"
        NENETS = "NEN", "Ненецкий автономный округ"
        KHANTY_MANSI = "KHM", "Ханты-Мансийский автономный округ"
        CHUKOTKA = "CHK", "Чукотский автономный округ"
        YAMAL_NENETS = "YAM", "Ямало-Ненецкий автономный округ"

    class Meta:
        verbose_name = "Адрес"
        verbose_name_plural = "Адреса"


    district = models.CharField(max_length=2, null=False, choices=District.choices, verbose_name='Федеральный округ')
    region = models.CharField(max_length=3, null=False, choices=Region.choices, verbose_name='Субъект')
    city = models.CharField(max_length=30, null=False, verbose_name='Населенный пункт')
    street_house = models.CharField(max_length=50, null=False, verbose_name='Улица и номер дома')
    note = models.TextField(max_length=300, null=True, blank=True)

    def __str__(self):
        return self.city + ' ' + self.street_house


class Club(models.Model):
    name = models.CharField(max_length=70, null=False, verbose_name='Название клуба')
    address = models.ForeignKey(Address, on_delete=models.CASCADE, verbose_name='Адрес')

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Клуб"
        verbose_name_plural = "Клубы"


class Unit(models.Model):
    lastname = models.CharField(max_length=25, null=False, validators=[name_validator],
                                       verbose_name='Фамилия')
    name = models.CharField(max_length=20, null=False, validators=[name_validator],
                                       verbose_name='Имя')
    patronymic = models.CharField(max_length=25, null=False, validators=[name_validator],
                                       verbose_name='Отчество')
    club = models.ForeignKey(Club, on_delete=models.PROTECT, verbose_name="Клуб")
    birthday = models.DateField(null=False, verbose_name="День рождения")

    @property
    def ful_name(self):
        return self.lastname + self.name + self.patronymic

    class Meta:
        abstract = True


class Trainer(Unit):
    address = models.ManyToManyField(Address, related_name='addresses', verbose_name="Адреса")
    phone = models.IntegerField(null=True, blank=True, validators=[phone_validator], verbose_name="Номер телефона")
    description = TextField(max_length=1500, null=True, blank=True, verbose_name="Описание")
    hidden = models.BooleanField(default=False)
    hidden_at = models.DateField(null=True, blank=True)
    photo = models.ImageField(null=True,
                              blank=True,
                              upload_to=create_path_file(directory='images/trainer/'),
                              verbose_name="Фото")

    def __str__(self):
        return self.lastname + ' ' + self.name[0] + '.' + self.patronymic[0] + '.'

    class Meta:
        verbose_name = "Тренер"
        verbose_name_plural = "Тренеры"


class Athlete(Unit):
    class Level(models.TextChoices):
        NONE = "NN", "отсутстсвует"
        FIRST_JUNIOR = "1J", "1 юношеский"
        SECOND_JUNIOR = "2J", "2 юношеский"
        THIRD_JUNIOR = "3J", "3 юношеский"
        FIRST_SPORT = "1S", "1 спортивный"
        SECOND_SPORT = "2S", "2 спортивный"
        THIRD_SPORT = "3S", "3 спортивный"
        CMS = "KM", "Кандидат в МС"
        MS = "MS", "Мастер спорта"
        MSIC = "MK", "МСМК"

    level = models.CharField(max_length=2, null=False, choices=Level.choices, verbose_name='Разряд (звание)')
    trainer = models.ForeignKey(Trainer, on_delete=models.PROTECT)
    hidden = models.BooleanField(default=False)
    hidden_at = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name = "Спортсмен"
        verbose_name_plural = "Спортсмены"

    def __str__(self):
        return self.lastname + ' ' + self.name + ' ' + self.patronymic + ' ' + self.birthday.strftime('%d.%m.%Y')


class Discipline(models.Model):
    name = models.CharField(max_length=120, null=False, verbose_name="Наименование раздела")
    code = models.CharField(max_length=11, null=False, unique=True, verbose_name="Код из реестра видов спорта")
    max_weight = models.IntegerField(null=True, blank=True, verbose_name="Максимальный вес")

    class Meta:
        verbose_name = "Дисциплина"
        verbose_name_plural = "Дисциплины"

    def __str__(self):
        return self.name


class Competition(models.Model):
    class Sport(models.TextChoices):
        Viet_vo_dao = "VVD", "Вьет Во Дао"

    sport = models.CharField(max_length=3, default='Вид спорта', choices=Sport.choices, verbose_name="Вид спорта")
    date = models.DateField(null=False, verbose_name="Дата соревнований")
    address = models.ForeignKey(Address, null=False, on_delete=models.PROTECT, verbose_name="Адрес проведения")
    name = models.CharField(max_length=150, null=False, verbose_name='Наименование соревнования')

    class Meta:
        verbose_name = "Сооевнование"
        verbose_name_plural = "Соревнования"

    def __str__(self):
        return self.name


class Section(models.Model):
    MALE = 'MALE'
    FEMALE = 'FEMALE'

    AGE_BORDERS = (
        (13, 'мальчики', 'девочки'),
        (15, 'юноши', 'девушки'),
        (18, 'юниоры', 'юниорки'),
    )

    DEFAULT_NAMES = ('мужчины', 'женщины')

    competition = models.ForeignKey(Competition, on_delete=models.CASCADE, null=False, verbose_name="Соревнование")
    gender = models.CharField(max_length=10, choices=[(MALE, 'Муж'), (FEMALE, 'Жен')], verbose_name="Пол")
    max_age = models.IntegerField(null=False, verbose_name="Максимальный возраст")
    discipline = models.ForeignKey(Discipline, on_delete=models.PROTECT, verbose_name="Дисциплина")

    @property
    def participants_group(self):
        for limit, male_name, female_name in self.AGE_BORDERS:
            if self.max_age <= limit:
                return male_name if self.gender == self.MALE else female_name
            return self.DEFAULT_NAMES[0] if self.gender == self.MALE else self.DEFAULT_NAMES[1]

    class Meta:
        verbose_name = "Раздел соревнования"
        verbose_name_plural = "Разделы соревнования"

    def __str__(self):
        return self.competition.name + ' ' + self.discipline.name + ' ' + str(self.max_age) + ' лет ' + self.get_gender_display()


class Couple(models.Model):
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    number = models.IntegerField(null=True)
    first = models.ForeignKey(Athlete, on_delete=models.PROTECT, related_name='first')
    second = models.ForeignKey(Athlete, on_delete=models.PROTECT, related_name='second')
    winer = models.ForeignKey(Athlete, on_delete=models.PROTECT, null=True, related_name='winner')
    first_parent = models.ForeignKey('self', on_delete=models.CASCADE,
                               related_name='first_children', null=True,
                               blank=True
    )
    second_parent = models.ForeignKey('self', on_delete=models.CASCADE,
                                     related_name='second_children', null=True,
                                     blank=True
    )


class Participant(models.Model):
    athlete = models.ForeignKey(Athlete, on_delete=models.PROTECT, related_name='participant', null=True, blank=True)
    competition = models.ForeignKey(Competition, null=False, on_delete=models.CASCADE)
    section = models.ManyToManyField(Section, related_name='sections', null=True, blank=True)
    couple = models.ForeignKey(Couple, null=True, blank=True, on_delete=models.CASCADE)
    weight = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)

    class Meta:
        verbose_name = "Участник"
        verbose_name_plural = "Участники"

    def __str__(self):
        return self.competition.name + ' ' + self.athlete.name + ' ' + self.athlete.lastname + ' ' + str(self.weight)