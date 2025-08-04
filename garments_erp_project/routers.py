# garments_erp_project/routers.py

class GlobalDataRouter:
    """
    একটি ডেটাবেস রাউটার যা মডেলের উপর ভিত্তি করে ডেটাবেস অপারেশন নিয়ন্ত্রণ করে।
    """
    route_app_labels = {
        'auth': 'master_db',         # <--- নিশ্চিত করুন এটি আছে
        'admin': 'master_db',        # <--- নিশ্চিত করুন এটি আছে
        'contenttypes': 'master_db', # <--- নিশ্চিত করুন এটি আছে
        'sessions': 'master_db',     # <--- নিশ্চিত করুন এটি আছে
        'master_data': 'master_db',  # Company, CustomUser মডেল master_db তে যাবে
        'buyer': 'buyer_db',         # Buyer মডেল buyer_db তে যাবে
        'product': 'product_db',     # ItemCategory, Item মডেল product_db তে যাবে
    }

    def db_for_read(self, model, **hints):
        """
        পড়ার (read) অপারেশনের জন্য কোন ডেটাবেস ব্যবহার করা হবে তা নির্ধারণ করে।
        """
        if model._meta.app_label in self.route_app_labels:
            return self.route_app_labels[model._meta.app_label]
        return 'default' # অন্যান্য অ্যাপের জন্য ডিফল্ট ডেটাবেস (যদি থাকে)

    def db_for_write(self, model, **hints):
        """
        লেখার (write) অপারেশনের জন্য কোন ডেটাবেস ব্যবহার করা হবে তা নির্ধারণ করে।
        """
        if model._meta.app_label in self.route_app_labels:
            return self.route_app_labels[model._meta.app_label]
        return 'default'

    def allow_relation(self, obj1, obj2, **hints):
        """
        দুটি মডেল ইনস্ট্যান্সের মধ্যে সম্পর্ক (ForeignKey, ManyToMany) অনুমোদিত কিনা তা নির্ধারণ করে।
        """
        # যদি উভয় অবজেক্ট একই ডেটাবেসে থাকে, সম্পর্ক অনুমোদিত।
        if obj1._state.db == obj2._state.db:
            return True
        
        # যদি master_db এর মডেলগুলো (যেমন CustomUser) default DB এর মডেলের সাথে সম্পর্ক রাখে
        # (যদিও এখন auth, admin master_db তে যাচ্ছে, এটি ভবিষ্যতের ক্রস-DB সম্পর্কের জন্য সহায়ক)
        if (obj1._state.db == 'master_db' and obj2._state.db == 'default') or \
           (obj1._state.db == 'default' and obj2._state.db == 'master_db'):
            return True
        
        # অন্যান্য ক্রস-ডেটাবেস সম্পর্ক ডিফল্টভাবে অনুমোদিত নয়।
        return None

    def allow_migrate(self, db, app_label, model_name=None, **hints):
        """
        কোন ডেটাবেসে কোন অ্যাপের মডেল মাইগ্রেট করা যাবে তা নির্ধারণ করে।
        """
        if app_label in self.route_app_labels:
            # শুধুমাত্র নির্দিষ্ট ডেটাবেসে সংশ্লিষ্ট অ্যাপের মাইগ্রেশন অনুমোদিত।
            return db == self.route_app_labels[app_label]
        # যদি কোনো অ্যাপ route_app_labels এ না থাকে, তাহলে সেটি default ডেটাবেসে মাইগ্রেট হবে।
        return db == 'default'
