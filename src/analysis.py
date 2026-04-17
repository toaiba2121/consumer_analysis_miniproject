import csv
from collections import Counter
import pymongo
from pymongo.errors import ConnectionFailure, OperationFailure
from scipy.stats import pearsonr
from dotenv import load_dotenv
import os

load_dotenv()

class Consumer:
    def __init__(self, age, gender, income, spending, category):
        self.age = int(age)
        self.gender = gender
        self.income = float(income)
        self.spending = float(spending)
        self.category = category

    def age_group(self):
        if self.age < 30:
            return "Young"
        elif self.age < 50:
            return "Middle"
        else:
            return "Senior"


def load_consumers(filepath):
    consumers = []
    with open(filepath, 'r', encoding='utf-8') as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            if len(row) == 5:
                age, gender, income, spending, category = row
                consumers.append(Consumer(age, gender, income, spending, category))
    return consumers


def avg_spending_by_group(consumers):
    groups = {"Young": [], "Middle": [], "Senior": []}
    for c in consumers:
        groups[c.age_group()].append(c.spending)
    avg = {}
    for group, values in groups.items():
        avg[group] = sum(values) / len(values) if values else 0.0
    return avg


def most_popular_category(consumers):
    cats = [c.category for c in consumers]
    return Counter(cats).most_common(1)[0][0]


def correlation_income_spending(consumers):
    incomes = [c.income for c in consumers]
    spendings = [c.spending for c in consumers]
    corr, _ = pearsonr(incomes, spendings)
    return corr


def save_to_mongodb(analysis_results, db_name="consumer_analysis", collection_name="results"):
    """حفظ نتائج التحليل في MongoDB باستخدام نفس الكود الذي نجح"""
    from pymongo import MongoClient
    from pymongo.errors import ServerSelectionTimeoutError, OperationFailure

    CONNECTION_STRING = "mongodb+srv://aya2121:linaaya2121@cluster1.bqo6w8u.mongodb.net/?appName=Cluster1"
    
    try:
        client = MongoClient(CONNECTION_STRING, serverSelectionTimeoutMS=5000)
        client.admin.command('ping')  # اختبار الاتصال
        db = client[db_name]
        collection = db[collection_name]
        result = collection.insert_one(analysis_results)
        print(f"تم حفظ النتائج في MongoDB بنجاح. ID: {result.inserted_id}")
        return True
    except ServerSelectionTimeoutError:
        print("خطأ: لم يتم العثور على خادم MongoDB. تحقق من الرابط أو الشبكة.")
        return False
    except OperationFailure as e:
        print(f"خطأ في المصادقة أو الصلاحيات: {e}")
        return False
    except Exception as e:
        print(f"خطأ غير متوقع: {type(e).__name__} - {e}")
        return False