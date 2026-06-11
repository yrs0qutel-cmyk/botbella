from highrise import BaseBot
from highrise.models import SessionMetadata, User
from highrise.__main__ import main, BotDefinition
import asyncio
import random

class DanceBot(BaseBot):

    async def on_start(self, session_metadata: SessionMetadata):
        print("💃 Bot is online!")

    async def on_user_join(self, user: User, position):

        # 🎲 multiple welcome messages
        welcomes = [
            f"👋 Welcome @{user.username} to the party!",
            f"✨ Hey @{user.username}, enjoy your stay!",
            f"💃 @{user.username} just joined the vibe!",
            f"🎉 Welcome @{user.username}! Let's have fun!",
            f"🔥 Yo @{user.username}, you're now in the room!"
        ]

        message = random.choice(welcomes)

        await self.highrise.chat(message)

        # 💃 dance on join
        await self.highrise.emote("dance")

    async def on_chat(self, user: User, message: str):
        msg = message.lower()

        if msg == "!dance":
            await self.highrise.chat("💃 Dancing time!")
            await self.highrise.emote("dance")

        if msg == "!stop":
            await self.highrise.chat("🛑 Stopped!")
            await self.highrise.emote("idle")


async def run_bot():
    await main([
        BotDefinition(
            bot=DanceBot(),
            room_id="696cbb9a135ecd6d9ec479ee",
            api_token="fb3fb95fe340f769c47e2e829dad07805e3238ee7c96bdbf2002f7bea504e750"
        )
    ])

if __name__ == "__main__":
    asyncio.run(run_bot())