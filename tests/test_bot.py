import unittest
from types import SimpleNamespace
from unittest.mock import AsyncMock

import bot


class ContentTests(unittest.TestCase):
    def test_profile_limits(self):
        self.assertLessEqual(len(bot.NAME), 64)
        self.assertLessEqual(len(bot.ABOUT), 120)
        self.assertLessEqual(len(bot.DESCRIPTION), 512)

    def test_three_buttons(self):
        self.assertEqual(sum(map(len, bot.MENU.keyboard)), 3)

    def test_content(self):
        self.assertEqual(len(bot.LESSONS), 10)
        self.assertEqual(len(bot.TERMS), 18)
        self.assertEqual(len(bot.QUESTIONS), 10)
        for i, (_, choices, correct, explanation) in enumerate(bot.QUESTIONS):
            self.assertEqual(len(choices), 3)
            self.assertIn(correct, "ABC")
            self.assertTrue(explanation)
            self.assertIn("Type A, B or C", bot.question_text(i))


class InteractionTests(unittest.IsolatedAsyncioTestCase):
    async def asyncSetUp(self):
        self.message = SimpleNamespace(text="", reply_text=AsyncMock())
        self.update = SimpleNamespace(effective_message=self.message)
        self.context = SimpleNamespace(user_data={})

    async def send(self, text):
        self.message.text = text
        await bot.handle_text(self.update, self.context)
        return self.message.reply_text.call_args.args[0]

    async def test_lesson_and_glossary(self):
        self.assertIn("1/10", await self.send(bot.LESSON))
        self.assertIn("2/10", await self.send(bot.LESSON))
        self.assertIn("1/18", await self.send(bot.GLOSSARY))

    async def test_quiz(self):
        self.assertIn("1/10", await self.send(bot.QUIZ))
        self.assertIn("Please type", await self.send("invalid"))
        for _, _, correct, _ in bot.QUESTIONS:
            response = await self.send(correct)
        self.assertIn("10/10", response)
        self.assertNotIn("quiz", self.context.user_data)

    async def test_wrong_answer_and_cancel(self):
        await self.send(bot.QUIZ)
        self.assertIn("correct answer is B", await self.send("A"))
        await bot.start(self.update, self.context)
        self.assertNotIn("quiz", self.context.user_data)

    async def test_profile(self):
        api = SimpleNamespace(
            get_me=AsyncMock(return_value=SimpleNamespace(username=bot.USERNAME)),
            set_my_name=AsyncMock(), set_my_short_description=AsyncMock(),
            set_my_description=AsyncMock(), set_my_commands=AsyncMock()
        )
        await bot.post_init(SimpleNamespace(bot=api))
        api.set_my_name.assert_awaited_once_with(bot.NAME)
        api.set_my_short_description.assert_awaited_once_with(bot.ABOUT)
        api.set_my_description.assert_awaited_once_with(bot.DESCRIPTION)
        api.get_me.return_value.username = "wrong_bot"
        with self.assertRaises(RuntimeError):
            await bot.post_init(SimpleNamespace(bot=api))


if __name__ == "__main__":
    unittest.main()
