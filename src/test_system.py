from pytest import mark
from telethon import TelegramClient
from telethon.tl.custom.message import Message
from telethon.sessions import StringSession


api_id = 28680618
api_hash = "9309410cc6c2942b4baa4cb2cc9f7146"
session = "1ApWapzMBu43x9k1Q51uEWLgiW-eJgdVYtNUvuiPGrMbSdgn_HWeQUXctHsvQpYSbR2FZ7Ocy1yasRGVVVh726_rah3CwjTY8GT0S9M9BFqL54YCm9gM3DWNO7m5jJe2o-lf3UWxzUaauo7Z9D02x9KKMYh02FD4CwGXgDlF2xpBdPPuynWRt3N-sSox6sFvE556YI2LDhAclGH-wbY81havoENY6lWaOQr0YquLes1eg9dadTSUQ7vMhUdfvGg53kWspYefJ_I9nypGZv27BxJNw_5C_mBjbGl6BmyM_dCd0bLobnlt9EdKgE9Nr5aJJ6OKxalizWuFZFclwp2gPiS9rOLXPx5U="

#Неправильный ввод тэга при просмотре обявлений других пользователей
@mark.asyncio
async def test_review():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/review")

            resp: Message = await conv.get_response()

            assert 'Сперва выберите тэг, который Вас интересует' in resp.raw_text

            await conv.send_message("Аааа?")

            resp: Message = await conv.get_response()

            assert 'Ну нет, выбери уже существующие тэги!' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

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

#Редактирование объявления без объявлений
@mark.asyncio
async def test_update_empty():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'У вас нет ни одного объявления!' in resp.raw_text

#Создание объявления и попытка создать объявление с идентичным именем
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

            await conv.send_message("/create")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте создадим Ваше объявление! Для начала напишите название товара' in resp.raw_text

            await conv.send_message("Телефон")

            resp: Message = await conv.get_response()

            assert 'Вы уже создавали этот товар! Придумайте что-то другое' in resp.raw_text

            await conv.send_message("Игрушка")

            resp: Message = await conv.get_response()

            assert 'Прекрасное название! Теперь отправьте фото Вашего товара' in resp.raw_text

            await conv.send_file("orig.png")

            resp: Message = await conv.get_response()

            assert 'Предложение почти создано, придумайте описание Вашего товара' in resp.raw_text

            await conv.send_message("Очень мягкая игрушка")

            resp: Message = await conv.get_response()

            assert 'А теперь выберите тэг товара' in resp.raw_text

            await conv.send_message("Игрушки 🧸")

            resp: Message = await conv.get_response()

            assert 'Отлично, у Вас получилось вот такое объявление:' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушка\n\nОчень мягкая игрушка\n\nТэг: Игрушки 🧸' in resp.raw_text

#Отмена создания объявления
@mark.asyncio
async def test_create_cancel():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()

        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/create")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте создадим Ваше объявление! Для начала напишите название товара' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text

#Отмена редактирования во время выбора объявлений
@mark.asyncio
async def test_update_cancel():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            resp: Message = await conv.get_response()

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text

#Попытка отредактировать название объявления на существующее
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

            assert '2. Игрушка' in resp.raw_text

            await conv.send_message("2")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушка\n\nОчень мягкая игрушка\n\nТэг: Игрушки 🧸' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Название")

            resp: Message = await conv.get_response()

            assert 'Отлично, напишите новое название!' in resp.raw_text

            await conv.send_message("Телефон")

            resp: Message = await conv.get_response()

            assert 'У вас уже существует такой товар! Придумайте что-то другое' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text

#Отмена редактирования фото в объявлении
@mark.asyncio
async def test_update_photo_cancel():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '2. Игрушка' in resp.raw_text

            await conv.send_message("2")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушка\n\nОчень мягкая игрушка\n\nТэг: Игрушки 🧸' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Фото")

            resp: Message = await conv.get_response()

            assert 'Прекрасно, пришлите новое фото!' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text

#Отмена редактирования описания в объявлении
@mark.asyncio
async def test_update_descr_cancel():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '2. Игрушка' in resp.raw_text

            await conv.send_message("2")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушка\n\nОчень мягкая игрушка\n\nТэг: Игрушки 🧸' in resp.raw_text

            resp: Message = await conv.get_response()


            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Описание")

            resp: Message = await conv.get_response()

            assert 'Хорошо, напишите новое описание!' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text

#Отмена редактирования тэга в объявлении
@mark.asyncio
async def test_update_tag_cancel():
    # Create a conversation
    async with TelegramClient(StringSession(session), api_id, api_hash,system_version='4.16.30-vxCUSTOM', timeout= 5) as client:
        client.connect()
        async with client.conversation("@AmikoLoverBot", timeout=5) as conv:

            await conv.send_message("/update")

            resp: Message = await conv.get_response()

            assert 'Хорошо, давайте просмотрим все Ваши объявления! Выберите то, которое хотите отредактировать (Отправь цифру!)' in resp.raw_text

            resp: Message = await conv.get_response()

            assert '2. Игрушка' in resp.raw_text

            await conv.send_message("2")

            resp: Message = await conv.get_response()

            assert 'Такой Заказ Есть!' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Игрушка\n\nОчень мягкая игрушка\n\nТэг: Игрушки 🧸' in resp.raw_text

            resp: Message = await conv.get_response()

            assert 'Выберите, что хотите поменять в заявке (Или удалить её)' in resp.raw_text

            await conv.send_message("Тэг")

            resp: Message = await conv.get_response()

            assert 'Выберите новый тэг товара' in resp.raw_text

            await conv.send_message("/cancel")

            resp: Message = await conv.get_response()

            assert 'Как скажете, возвращаю Вас в главное меню' in resp.raw_text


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

