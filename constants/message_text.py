from dataclasses import dataclass


@dataclass
class MessageText:
    HELLO_FOR_NEW_USER = "Добрый день, вы добавлены как новый пользователь, скоро администратор назначит вам роль"
    BECAME_ADMIN = 'Стать админом'
    WAITING_FOR_ADMIN = "Дождитесь пока администратор предоставит вам права"
    MAIN_MENU = 'Выберите необходимое действие'
    ADD_PR_MESSAGE = 'Приложите ПР для рассылки'
