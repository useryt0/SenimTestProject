# Senim Test Project

Демонстрация простого функционала регистрации и аутентификации используя JWT, а также создания и получения отчетов

## Как запустить проект используя Docker compose:
1. В терминале в главной директории проекта запустите:
   
`docker compose build && docker compose up -d`

3. Запустите миграции:
   
`docker compose exec web python manage.py makemigrations && docker compose exec web python manage.py migrate`

4. Создайте администратора вручную
   
`docker compose exec web python manage.py createsuperuser`

5. После запуска и создания администратора, API будут доступны на localhost:8000/playground

## Описание
Аутентификация основана на стандартной Django модели User. Разделение на роли происходит также на основе стандартных полей is_staff (сотрудник) и is_superuser (администратор)

Для логина также используется стандартный функционал который возвращает refresh и access JWT token'ы после ввода username'a и пароля. 

Проверка доступа идет через JWT-token который предоставляется в Header'е Authentication: Bearer <token>

/auth/login: Возвращает token для пользователя 
/auth/me: возвращает username, роль, и дату создания аккаунта аутентифицированного пользователя
/auth/refresh: используется для обновления token'а (если надо будет подключить frontend)
GET /reports: возвращает все отчеты если пользователь админ, и только свои собственные репорты если пользователь staff
POST /reports: создает новый отчет с категорией и текстом

Также я добавил все отчеты во встроенную админ панель, которую можно найти на localhost:8000/admin, где есть фильтры, сортировка и поиск по полям
