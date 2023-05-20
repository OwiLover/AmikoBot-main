from pytest import mark
from telethon import TelegramClient
from telethon.tl.custom.message import Message
from telethon.sessions import StringSession
import time

api_id = 28680618
api_hash = "9309410cc6c2942b4baa4cb2cc9f7146"
session = "1ApWapzMBu43x9k1Q51uEWLgiW-eJgdVYtNUvuiPGrMbSdgn_HWeQUXctHsvQpYSbR2FZ7Ocy1yasRGVVVh726_rah3CwjTY8GT0S9M9BFqL54YCm9gM3DWNO7m5jJe2o-lf3UWxzUaauo7Z9D02x9KKMYh02FD4CwGXgDlF2xpBdPPuynWRt3N-sSox6sFvE556YI2LDhAclGH-wbY81havoENY6lWaOQr0YquLes1eg9dadTSUQ7vMhUdfvGg53kWspYefJ_I9nypGZv27BxJNw_5C_mBjbGl6BmyM_dCd0bLobnlt9EdKgE9Nr5aJJ6OKxalizWuFZFclwp2gPiS9rOLXPx5U="

#Ввод команды /ping
@mark.asyncio
async def test_ping():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()

        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/ping")

            resp: Message = await conv.get_response()

            assert 'Pong' in resp.raw_text
        
#Ввод команды /start
@mark.asyncio
async def test_start():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()

        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/start")

            resp: Message = await conv.get_response()

            assert 'Приветик, Даня, я трейд Бот Амико! Ты можешь создавать объявления или просматривать их, для этого нажми на соответствующую панель в меню, или напиши ручками "Создать" или "Просмотреть"' in resp.raw_text

#Удаление всех объявлений
@mark.asyncio
async def test_update_delete_all():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:
            flag = True
            while flag!=False:

                await conv.send_message("/update")

                resp: Message = await conv.get_response()
                if (resp.raw_text!='У вас нет ни одного объявления!'):

                    assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

                    resp: Message = await conv.get_response()

                    await conv.send_message("1")

                    resp: Message = await conv.get_response()

                    assert 'Такой Заказ Есть!' in resp.raw_text

                    resp: Message = await conv.get_response()

                    resp: Message = await conv.get_response()

                    assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

                    await conv.send_message("Удалить Объявление")

                    resp: Message = await conv.get_response()
            
                    assert 'Вы уверены, что хотите удалить это объявление?' in resp.raw_text

                    await conv.send_message("Да")

                    resp: Message = await conv.get_response()

                    assert 'Объявление удалено' in resp.raw_text
                else: flag = False
            assert 'У вас нет ни одного объявления!' in resp.raw_text

#Создание объявления
@mark.asyncio
async def test_create():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()

        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/create")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте создадим Ваше объявление! Для начала напишите название товара' in resp.raw_text

            await conv.send_message("Телефон")

            resp: Message = await conv.get_response()

            assert 'Прекрасное название! Теперь отправьте фото Вашего товара' in resp.raw_text

            await conv.send_file("phone.png")

            resp: Message = await conv.get_response()

            assert 'Предложение почти создано, придумайте описание Вашего товара' in resp.raw_text

            await conv.send_message("Классный телефон, продам за дёшево!")

            resp: Message = await conv.get_response()

            assert 'А теперь выберите тэг товара' in resp.raw_text

            await conv.send_message("Электроника 📱")

            resp: Message = await conv.get_response()

            assert 'Отлично, у Вас получилось вот такое объявление:' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Телефон\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

#Просмотр объявлений
@mark.asyncio
async def test_review():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/review")

            resp: Message = await conv.get_response()

            assert 'Сперва выберите тэг, который Вас интересует' in resp.raw_text

            await conv.send_message("Животные 🐶")

            resp: Message = await conv.get_response()

            while resp.raw_text != "Перед Вами список всех доступных объявлений!":
                resp: Message = await conv.get_response()

            assert 'Перед Вами список всех доступных объявлений!' in resp.raw_text

#Режим обновления объявления
@mark.asyncio
async def test_update():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '1. Телефон' in resp.raw_text

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Телефон\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Назад")

            resp: Message = await conv.get_response()

            assert 'Хорошо, теперь вы в главном меню!' in resp.raw_text

#Обновление имени
@mark.asyncio
async def test_update_name():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '1. Телефон' in resp.raw_text

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Телефон\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Название")

            resp: Message = await conv.get_response()

            assert 'Отлично, напишите новое название!' in resp.raw_text

            await conv.send_message("аЙФОН Про")

            resp: Message = await conv.get_response()

            assert 'Имя обновлено! Желаете поменять что-нибудь ещё в этом объявлении?' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'аЙФОН Про\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            await conv.send_message("Назад")

            resp: Message = await conv.get_response()

            assert 'Хорошо, теперь вы в главном меню!' in resp.raw_text

#Обновление фото
@mark.asyncio
async def test_update_photo():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '1. аЙФОН Про' in resp.raw_text

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'аЙФОН Про\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Фото")

            resp: Message = await conv.get_response()

            assert 'Прекрасно, пришлите новое фото!' in resp.raw_text

            await conv.send_file("phone2.png")

            resp: Message = await conv.get_response()

            assert 'Фото обновлено! Желаете поменять что-нибудь ещё в этом объявлении?' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'аЙФОН Про\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            await conv.send_message("Назад")

            resp: Message = await conv.get_response()

            assert 'Хорошо, теперь вы в главном меню!' in resp.raw_text

#Обновление описания
@mark.asyncio
async def test_update_description():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '1. аЙФОН Про' in resp.raw_text

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'аЙФОН Про\n\nКлассный телефон, продам за дёшево!\n\nТэг: Электроника 📱' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Описание")

            resp: Message = await conv.get_response()

            assert 'Хорошо, напишите новое описание!' in resp.raw_text

            await conv.send_message("Ну очень крутой телефон, точно не подделка!")

            resp: Message = await conv.get_response()

            assert 'Описание обновлено! Желаете поменять что-нибудь ещё в этом объявлении?' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'аЙФОН Про\n\nНу очень крутой телефон, точно не подделка!\n\nТэг: Электроника 📱' in resp.raw_text

            await conv.send_message("Назад")

            resp: Message = await conv.get_response()

            assert 'Хорошо, теперь вы в главном меню!' in resp.raw_text

#Обновление тэга
@mark.asyncio
async def test_update_tag():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '1. аЙФОН Про' in resp.raw_text

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Электроника 📱' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Тэг")

            resp: Message = await conv.get_response()

            assert 'Выберите новый тэг товара' in resp.raw_text

            await conv.send_message("Игрушки 🧸")

            resp: Message = await conv.get_response()

            assert 'Тэг обновлён! Желаете поменять что-нибудь ещё в этом объявлении?' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушки 🧸' in resp.raw_text

            await conv.send_message("Назад")

            resp: Message = await conv.get_response()

            assert 'Хорошо, теперь вы в главном меню!' in resp.raw_text

#Удаление объявления
@mark.asyncio
async def test_update_delete():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            await conv.send_message("1")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Удалить Объявление")

            resp: Message = await conv.get_response()
            
            assert 'Вы уверены, что хотите удалить это объявление?' in resp.raw_text

            await conv.send_message("Да")

            resp: Message = await conv.get_response()

            assert 'Объявление удалено' in resp.raw_text
            