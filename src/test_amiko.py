import functions as fs
import unittest
import sqlite3
import datetime

original_db = 'Amiko.db'

con = sqlite3.connect(original_db, check_same_thread=False)

cur=con.cursor()

class TestAmikoBot(unittest.TestCase):

   def test_addUser(self):

      id=1
      un='Vanya'

      cur.execute("DELETE FROM Users WHERE IdUser=?",(id,))
      con.commit()

      self.assertEqual(fs.addUser(id, un), "Новый Пользователь")

      cur.execute("DELETE FROM Users WHERE IdUser=?",(id,))
      con.commit()
        
   def test_addExUser(self):

      id=1
      un='Vanya'
      fs.addUser(id, un)

      result = fs.addUser(id, un)
      self.assertEqual(result, "Старый Пользователь")

      cur.execute("DELETE FROM Users WHERE IdUser=?",(id,))
      con.commit()

   def test_showUrOff(self):

      id=2
      un='Sanya'
      date = datetime.datetime.now()
      fs.addUser(id, un)

      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo 1', 'Description 1', date,  'Другое 🤔'))
      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 2', 'Photo 2', 'Description 2', date,  'Игрушки 🧸'))
      con.commit()

      expect = '1. Offer 1 \n2. Offer 2 \n'
      result = fs.showUrOff(id)
      self.assertEqual(str(result), expect)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      con.commit()

   def test_showUrOff_empty(self):

      id=2
      un='Sanya'
      date = datetime.datetime.now()
      fs.addUser(id, un)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      con.commit()

      expect = ''
      result = fs.showUrOff(id)
      self.assertEqual(str(result), expect)

   def test_tagValidCheck(self):

      self.assertIsNone(fs.tagCheck('Другое 🤔'))
   
   def test_tagUnvalidCheck(self):

      self.assertEqual(fs.tagCheck('Машинки'), 'Ну нет, выбери уже существующие тэги!')

   def test_updateOff_descr(self):

      id=4
      un='Nastya'
      date = datetime.datetime.now()
      fs.addUser(id, un)

      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Другое 🤔'))
      cur.execute("INSERT INTO Buffer (UserId, Name, PhotoId, Descr, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Другое 🤔'))
      con.commit()

      expect = ('Описание обновлено! Желаете поменять что-нибудь ещё в этом объявлении?')
      what="descr"
      new="Плюшевая игрушка, пережившая многое..."
      result = fs.updateOff(id, what, new)
      self.assertEqual(str(result[0]), expect)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      cur.execute("DELETE FROM Buffer WHERE UserId=?",(id,))
      con.commit()

   def test_updateOff_tag(self):
      id=4
      un='Nastya'
      fs.addUser(id, 'Nastya')
      date = datetime.datetime.now()

      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      cur.execute("INSERT INTO Buffer (UserId, Name, PhotoId, Descr, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      con.commit()

      expected_output = ('Тэг обновлён! Желаете поменять что-нибудь ещё в этом объявлении?')
      expected_output2 =(('Photo1', 'Offer 1\n\nDescription 1\n\nТэг: Животные 🐶'))
      result = fs.updateOff(id, 'tag', 'Животные 🐶')
      self.assertEqual(str(result[0]), expected_output)
      self.assertEqual(result[1], expected_output2)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      cur.execute("DELETE FROM Buffer WHERE UserId=?",(id,))
      con.commit()

   def test_updateOff_photo(self):
      id=4
      un='Nastya'
      fs.addUser(id, 'Nastya')
      date = datetime.datetime.now()

      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      cur.execute("INSERT INTO Buffer (UserId, Name, PhotoId, Descr, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      con.commit()

      expected_output = ('Фото обновлено! Желаете поменять что-нибудь ещё в этом объявлении?')
      expected_output2 =('Photo2', 'Offer 1\n\nDescription 1\n\nТэг: Электроника 📱')
      result = fs.updateOff(id, 'photo', 'Photo2')
      self.assertEqual(str(result[0]), expected_output)
      self.assertEqual(result[1], expected_output2)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      cur.execute("DELETE FROM Buffer WHERE UserId=?",(id,))
      con.commit()

   def test_updateOff_name(self):
      id=4
      un='Nastya'
      fs.addUser(id, 'Nastya')
      date = datetime.datetime.now()

      cur.execute("INSERT INTO Offers (UserId, Name, PhotoId, Description, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      cur.execute("INSERT INTO Buffer (UserId, Name, PhotoId, Descr, DateTime,  Tag) VALUES (?, ?, ?, ?, ?, ?)", (id, 'Offer 1', 'Photo1', 'Description 1', date,  'Электроника 📱'))
      con.commit()

      expected_output = ('Имя обновлено! Желаете поменять что-нибудь ещё в этом объявлении?')
      expected_output2 =('Photo1', 'Offer 2\n\nDescription 1\n\nТэг: Электроника 📱')
      result = fs.updateOff(id, 'name', 'Offer 2')
      self.assertEqual(str(result[0]), expected_output)
      self.assertEqual(result[1], expected_output2)

      cur.execute("DELETE FROM Offers WHERE UserId=?",(id,))
      cur.execute("DELETE FROM Buffer WHERE UserId=?",(id,))
      con.commit()

# Интеграционные тесты



       
       
       
       
