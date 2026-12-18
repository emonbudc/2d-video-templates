# 2D Video Templates

বাংলা 2D কার্টুন/গল্পের ভিডিওর জন্য রিইউজেবল টেমপ্লেট লাইব্রেরি — YouTube **16:9 (1920×1080)** ফরম্যাটে। সবই flat SVG কোডে আঁকা, তাই Remotion-এ সরাসরি বসে এবং প্রতিটা সিনে চেহারা হুবহু একই থাকে।

## কী আছে

- **characters/** — 48টা ক্যারেক্টার, transparent SVG (640×1140)। `characters/expressions/`-এ রফিকের ৬টা এক্সপ্রেশন (happy, sad, angry, surprised, think, love)।
- **backgrounds/** — 30টা ব্যাকগ্রাউন্ড, 1920×1080। নিচের মাঝখানটা ক্যারেক্টার দাঁড়ানোর জন্য ফাঁকা রাখা।
- **props/** — 36টা প্রপ/অবজেক্ট, transparent SVG (রিকশা, বাস, নৌকা, মোবাইল ইত্যাদি)।
- **catalog.json** — সব ফাইলের নাম/ভূমিকার তালিকা (প্রোগ্রাম থেকে পড়ার জন্য)।
- **tools/** — জেনারেটর স্ক্রিপ্ট; নতুন টেমপ্লেট যোগ বা রঙ বদলাতে এগুলো চালালেই সব ফাইল আবার তৈরি হয়:
  - `python3 tools/generate-characters.py`
  - `python3 tools/generate-backgrounds.py`
  - `python3 tools/generate-props.py`
  - `python3 tools/update-catalog.py`
- প্রিভিউ: প্রতিটা ফোল্ডারের `preview.html` ব্রাউজারে খুললেই সব একসঙ্গে দেখা যাবে।

## 16:9 সিনে বসানোর মাপ

1920×1080 সিনে প্রাপ্তবয়স্ক ক্যারেক্টার ~৪৮০–৫৪০px উঁচু, শিশু ~৩৬০px, বাবু ~২৮০px; পা ফ্লোর লাইনে রাখতে হবে।

## ক্যারেক্টার (48)

| নাম | ভূমিকা | ফাইল |
|---|---|---|
| রফিক | প্রধান ক্যারেক্টার | `characters/01-rafik.svg` |
| নুসরাত | স্ত্রী | `characters/02-nusrat.svg` |
| মা | মা | `characters/03-ma.svg` |
| বাবা | বাবা | `characters/04-baba.svg` |
| আরিফ | ছেলে | `characters/05-arif.svg` |
| সাকিব | বন্ধু | `characters/06-sakib.svg` |
| কামাল | দোকানদার | `characters/07-kamal-dokandar.svg` |
| সচিব সাহেব | ইউপি সচিব | `characters/08-secretary.svg` |
| স্যার | শিক্ষক | `characters/09-teacher.svg` |
| ডাক্তার আপা | ডাক্তার | `characters/10-doctor.svg` |
| কৃষক চাচা | কৃষক | `characters/11-farmer.svg` |
| মিম | স্কুলছাত্রী | `characters/12-mim.svg` |
| চেয়ারম্যান সাহেব | চেয়ারম্যান | `characters/13-chairman.svg` |
| হুজুর | ইমাম | `characters/14-hujur.svg` |
| গ্রাম পুলিশ | গ্রাম পুলিশ | `characters/15-gram-police.svg` |
| রিকশাচালক | রিকশাচালক | `characters/16-rickshaw.svg` |
| খালা | প্রতিবেশী | `characters/17-khala.svg` |
| দাদি | দাদি | `characters/18-dadi.svg` |
| তানিয়া | কলেজ ছাত্রী | `characters/19-tania.svg` |
| রিয়াদ | উদ্যোক্তা | `characters/20-riyad.svg` |
| ব্যাংক অফিসার | ব্যাংক কর্মকর্তা | `characters/21-bank-officer.svg` |
| সাংবাদিক | রিপোর্টার | `characters/22-journalist.svg` |
| মেকানিক | মেকানিক | `characters/23-mechanic.svg` |
| মাঝি চাচা | মাঝি | `characters/24-boatman.svg` |
| নার্স আপা | নার্স | `characters/25-nurse.svg` |
| রাইডার | ডেলিভারি রাইডার | `characters/26-rider.svg` |
| বাস চালক | চালক | `characters/27-driver.svg` |
| দর্জি খালা | দর্জি | `characters/28-tailor.svg` |
| প্রবাসী ভাই | প্রবাসী | `characters/29-expat.svg` |
| বাবু | শিশু | `characters/30-babu.svg` |
| পোস্টম্যান | ডাকপিয়ন | `characters/31-postman.svg` |
| ফেরিওয়ালা | ফেরিওয়ালা | `characters/32-hawker.svg` |
| দাদা | দাদা | `characters/33-dada.svg` |
| বোন | বোন | `characters/34-bon.svg` |
| ট্রাফিক পুলিশ | ট্রাফিক পুলিশ | `characters/35-traffic-police.svg` |
| মহিলা উদ্যোক্তা | উদ্যোক্তা | `characters/36-woman-entrepreneur.svg` |
| কসাই | কসাই | `characters/37-butcher.svg` |
| জেলে | জেলে | `characters/38-fisherman.svg` |
| ইলেকট্রিশিয়ান | ইলেকট্রিশিয়ান | `characters/39-electrician.svg` |
| নাপিত | নাপিত | `characters/40-barber.svg` |
| গৃহিণী | গৃহিণী | `characters/41-housewife.svg` |
| স্কুলছাত্র | স্কুলছাত্র | `characters/42-schoolboy.svg` |
| মাদ্রাসার ছাত্র | মাদ্রাসার ছাত্র | `characters/43-madrasa-student.svg` |
| কৃষাণী | কৃষাণী | `characters/44-woman-farmer.svg` |
| পুলিশ অফিসার | পুলিশ অফিসার | `characters/45-police-officer.svg` |
| উকিল | উকিল | `characters/46-lawyer.svg` |
| ইঞ্জিনিয়ার | ইঞ্জিনিয়ার | `characters/47-engineer.svg` |
| ফটোগ্রাফার | ফটোগ্রাফার | `characters/48-photographer.svg` |

## ব্যাকগ্রাউন্ড (30)

| নাম | ফাইল |
|---|---|
| গ্রামের উঠান | `backgrounds/01-gramer-uthan.svg` |
| বসার ঘর | `backgrounds/02-bosar-ghor.svg` |
| কম্পিউটার দোকান | `backgrounds/03-computer-dokan.svg` |
| ইউনিয়ন পরিষদ অফিস | `backgrounds/04-union-office.svg` |
| স্কুলের ক্লাসরুম | `backgrounds/05-classroom.svg` |
| বাজারের রাস্তা | `backgrounds/06-bazar-rasta.svg` |
| হাসপাতাল | `backgrounds/07-hospital.svg` |
| মসজিদ প্রাঙ্গণ | `backgrounds/08-mosque.svg` |
| নদীর ঘাট | `backgrounds/09-river-ghat.svg` |
| ধানক্ষেত | `backgrounds/10-paddy-field.svg` |
| বাসস্ট্যান্ড | `backgrounds/11-bus-stand.svg` |
| রাতের শোবার ঘর | `backgrounds/12-bedroom-night.svg` |
| রান্নাঘর | `backgrounds/13-kitchen.svg` |
| মুদি দোকানের ভেতর | `backgrounds/14-grocery-shop.svg` |
| রেলস্টেশন | `backgrounds/15-rail-station.svg` |
| শহরের রাস্তা | `backgrounds/16-city-road.svg` |
| পুকুরপাড় | `backgrounds/17-pond.svg` |
| মেলার মাঠ | `backgrounds/18-fair.svg` |
| অফিস রুম | `backgrounds/19-office-room.svg` |
| ব্যাংকের ভেতর | `backgrounds/20-bank.svg` |
| ফার্মেসি | `backgrounds/21-pharmacy.svg` |
| চায়ের দোকানের ভেতর | `backgrounds/22-tea-stall.svg` |
| খেলার মাঠ | `backgrounds/23-playground.svg` |
| বর্ষার রাস্তা | `backgrounds/24-rainy-road.svg` |
| গ্রামের হাট | `backgrounds/25-haat.svg` |
| স্কুল ভবন | `backgrounds/26-school-building.svg` |
| থানা | `backgrounds/27-police-station.svg` |
| বিয়ের হল | `backgrounds/28-wedding-hall.svg` |
| শীতের সকাল | `backgrounds/29-winter-morning.svg` |
| ছাদের ওপর রাত | `backgrounds/30-rooftop-night.svg` |

## প্রপস (36)

| নাম | ফাইল |
|---|---|
| রিকশা | `props/rickshaw.svg` |
| বাস | `props/bus.svg` |
| নৌকা | `props/boat.svg` |
| সাইকেল | `props/bicycle.svg` |
| গাছ | `props/tree.svg` |
| বাড়ি | `props/house.svg` |
| মোবাইল | `props/mobile.svg` |
| ল্যাপটপ | `props/laptop.svg` |
| টাকার বান্ডিল | `props/money.svg` |
| চায়ের কাপ | `props/tea-cup.svg` |
| বই | `props/book.svg` |
| ছাতা | `props/umbrella.svg` |
| সিএনজি | `props/cng.svg` |
| মোটরসাইকেল | `props/motorbike.svg` |
| ট্রেন | `props/train.svg` |
| গরু | `props/cow.svg` |
| ছাগল | `props/goat.svg` |
| মুরগি | `props/hen.svg` |
| বিড়াল | `props/cat.svg` |
| কুকুর | `props/dog.svg` |
| মাছ | `props/fish.svg` |
| স্কুল ব্যাগ | `props/school-bag.svg` |
| চেয়ার | `props/chair.svg` |
| টেবিল ফ্যান | `props/table-fan.svg` |
| ক্যামেরা | `props/camera.svg` |
| টিভি | `props/tv.svg` |
| ফ্রিজ | `props/fridge.svg` |
| আলমারি | `props/wardrobe.svg` |
| খাট | `props/bed.svg` |
| সোফা | `props/sofa.svg` |
| টিউবওয়েল | `props/tube-well.svg` |
| ঘুড়ি | `props/kite.svg` |
| বেলুন | `props/balloon.svg` |
| উপহারের বাক্স | `props/gift.svg` |
| কেক | `props/cake.svg` |
| হারিকেন | `props/lantern.svg` |

## স্টাইল

Flat 2D vector, গোল মাথা, `#222` আউটলাইন, নেভি `#16365E` + অ্যাকসেন্ট `#F2A93B` + ক্রিম `#FFF7EA` প্যালেট। নতুন টেমপ্লেট যোগ করলে এই স্টাইলই ধরে রাখতে হবে।
