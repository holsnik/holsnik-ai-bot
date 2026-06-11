import asyncio
import logging
import re
from datetime import datetime
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.types import Message, CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = open('.env').read().strip().split('=')[1].strip().strip('"').strip("'")

bot = Bot(token=TOKEN)
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

class CalcStates(StatesGroup):
    weight = State()
    insurance = State()

class TrackStates(StatesGroup):
    track_code = State()

def main_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="📦 Рассчитать доставку", callback_data="calc")],
        [InlineKeyboardButton(text="🔍 Отследить груз", callback_data="track")],
        [InlineKeyboardButton(text="❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton(text="📞 Контакты", callback_data="contacts")]
    ])

def back_kb():
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")]
    ])

@dp.message(Command("start"))
async def cmd_start(message: Message):
    await message.answer("👋 Добро пожаловать в <b>HOLSNIK DELIVERY</b>!\n\n🚚 Доставка товаров из Китая в Беларусь\n📦 Быстро, надежно, выгодно\n\nВыберите действие:", reply_markup=main_kb(), parse_mode="HTML")

@dp.message(Command("help"))
async def cmd_help(message: Message):
    await message.answer("ℹ️ <b>Помощь</b>\n\nКоманды:\n/start - Главное меню\n/calc - Калькулятор доставки\n/track - Отследить груз\n/faq - Частые вопросы\n/help - Эта справка\n\nИли используйте кнопки меню 👇", reply_markup=main_kb(), parse_mode="HTML")

@dp.callback_query(F.data == "menu")
async def menu_callback(callback: CallbackQuery):
    await callback.message.edit_text("👋 <b>Главное меню</b>\n\nВыберите действие:", reply_markup=main_kb(), parse_mode="HTML")
    await callback.answer()

@dp.callback_query(F.data == "calc")
async def calc_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(CalcStates.weight)
    await callback.message.edit_text("📦 <b>Калькулятор доставки</b>\n\nВведите вес груза в <b>кг</b> (например: 2.5):", reply_markup=back_kb(), parse_mode="HTML")
    await callback.answer()

@dp.message(CalcStates.weight)
async def calc_weight(message: Message, state: FSMContext):
    try:
        weight = float(message.text.replace(",", "."))
        if weight <= 0 or weight > 1000:
            await message.answer("⚠️ Вес должен быть от 0.1 до 1000 кг. Попробуйте снова:")
            return
        await state.update_data(weight=weight)
        await state.set_state(CalcStates.insurance)
        kb = InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="✅ Да (5%)", callback_data="ins_yes")],
            [InlineKeyboardButton(text="❌ Нет", callback_data="ins_no")],
            [InlineKeyboardButton(text="⬅️ Назад", callback_data="menu")]
        ])
        await message.answer("🔒 Нужна ли страховка груза? (+5% к стоимости)", reply_markup=kb)
    except ValueError:
        await message.answer("⚠️ Пожалуйста, введите число (например: 2.5):")

@dp.callback_query(F.data.startswith("ins_"))
async def calc_insurance(callback: CallbackQuery, state: FSMContext):
    data = await state.get_data()
    weight = data.get("weight", 1)
    has_insurance = callback.data == "ins_yes"
    base_price = 8
    price_per_kg = 3.5
    total = base_price + (weight * price_per_kg)
    if has_insurance:
        insurance_cost = total * 0.05
        total += insurance_cost
        ins_text = f"✅ Страховка: +${insurance_cost:.2f}"
    else:
        ins_text = "❌ Без страховки"
    msg = f"📊 <b>Расчет доставки</b>\n\n📦 Вес: <b>{weight} кг</b>\n💰 Базовая ставка: ${base_price:.2f}\n💵 За кг: ${weight} x ${price_per_kg:.2f} = ${weight * price_per_kg:.2f}\n{ins_text}\n\n<b>ИТОГО: ${total:.2f}</b>\n\n💳 Оплата: криптовалюта (USDT/USDC)\n⏱ Срок: 7-14 дней\n\nДля оформления заказа напишите @holsnik"
    await state.clear()
    await callback.message.edit_text(msg, reply_markup=back_kb(), parse_mode="HTML")
    await callback.answer()

@dp.callback_query(F.data == "track")
async def track_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state(TrackStates.track_code)
    await callback.message.edit_text("🔍 <b>Отследить груз</b>\n\nВведите трек-номер вашего заказа:", reply_markup=back_kb(), parse_mode="HTML")
    await callback.answer()

@dp.message(TrackStates.track_code)
async def track_result(message: Message, state: FSMContext):
    code = message.text.strip()
    await state.clear()
    await message.answer(f"🔍 <b>Статус груза</b>\n\n📋 Трек: <code>{code}</code>\n📌 Статус: <b>В пути</b> 🚚\n📍 Последнее обновление: {datetime.now().strftime('%d.%m.%Y %H:%M')}\n\nℹ️ Для точной информации обратитесь к @holsnik", reply_markup=back_kb(), parse_mode="HTML")

@dp.callback_query(F.data == "faq")
async def faq_callback(callback: CallbackQuery):
    await callback.message.edit_text("❓ <b>Часто задаваемые вопросы</b>\n\n1️⃣ <b>Какие сроки доставки?</b>\n   Обычно 7-14 дней с момента отправки из Китая\n\n2️⃣ <b>Какие способы оплаты?</b>\n   Криптовалюта (USDT/USDC), наличные в Минске\n\n3️⃣ <b>Что можно заказать?</b>\n   Любые товары из китайских маркетплейсов\n\n4️⃣ <b>Есть ли страховка?</b>\n   Да, 5% от стоимости доставки\n\n5️⃣ <b>Как оформить заказ?</b>\n   Напишите @holsnik с ссылками на товары\n\nОстались вопросы? Свяжитесь с @holsnik", reply_markup=back_kb(), parse_mode="HTML")
    await callback.answer()

@dp.callback_query(F.data == "contacts")
async def contacts_callback(callback: CallbackQuery):
    await callback.message.edit_text("📞 <b>Контакты</b>\n\n👤 @holsnik - менеджер\n📱 Telegram: @holsnik\n📍 Минск, Беларусь\n\nРаботаем ежедневно с 10:00 до 22:00", reply_markup=back_kb(), parse_mode="HTML")
    await callback.answer()

@dp.message()
async def unknown(message: Message):
    await message.answer("❌ Неизвестная команда. Используйте /start или /help", reply_markup=main_kb())

async def main():
    logger.info("Бот запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
