import datetime
from django.utils import timezone
from django.contrib.auth.models import User
from accounts.models import Profile
from events.models import Category, Speaker, Event, EventSession
from bookings.models import TicketType, Booking, Payment
from community.models import Forum, Discussion, Comment, Group
from notifications.models import Notification, Message, Announcement

print("Seeding database...")

now = timezone.now()

admin, _ = User.objects.get_or_create(username='admin', defaults={
    'email': 'admin@example.com',
    'is_staff': True,
    'is_superuser': True,
})
admin.set_password('admin123')
admin.save()
Profile.objects.get_or_create(user=admin, defaults={
    'bio': 'Platform administrator',
    'is_organizer': True,
})

# ============================================================
# 1. CREATE 6 NEW USERS WITH PROFILES
# ============================================================
users_data = [
    {
        'username': 'jane_smith',
        'email': 'jane@example.com',
        'first_name': 'Jane',
        'last_name': 'Smith',
        'password': 'test123456',
        'bio': 'Experienced event planner with over 10 years in the industry. Passionate about creating memorable experiences that bring people together. Organizer of multiple successful tech and business conferences.',
        'phone': '+1-555-0101',
        'location': 'San Francisco, CA',
        'website': 'https://janesmithevents.com',
        'is_organizer': True,
    },
    {
        'username': 'mike_johnson',
        'email': 'mike@example.com',
        'first_name': 'Mike',
        'last_name': 'Johnson',
        'password': 'test123456',
        'bio': 'Tech enthusiast and software engineer specializing in cloud computing and DevOps. Love attending hackathons and contributing to open-source projects. Always eager to learn new technologies.',
        'phone': '+1-555-0102',
        'location': 'Seattle, WA',
        'website': 'https://mikejohnson.dev',
        'is_organizer': False,
    },
    {
        'username': 'emma_davis',
        'email': 'emma@example.com',
        'first_name': 'Emma',
        'last_name': 'Davis',
        'password': 'test123456',
        'bio': 'Certified wellness coach and yoga instructor. I help people find balance through mindfulness, meditation, and healthy living. Organizer of wellness retreats and workshops.',
        'phone': '+1-555-0103',
        'location': 'Portland, OR',
        'website': 'https://emmadaviswellness.com',
        'is_organizer': True,
    },
    {
        'username': 'alex_brown',
        'email': 'alex@example.com',
        'first_name': 'Alex',
        'last_name': 'Brown',
        'password': 'test123456',
        'bio': 'Multimedia artist and graphic designer with a passion for urban art and photography. I exhibit my work internationally and love collaborating with other creative minds.',
        'phone': '+1-555-0104',
        'location': 'New York, NY',
        'website': 'https://alexbrown.art',
        'is_organizer': False,
    },
    {
        'username': 'sarah_wilson',
        'email': 'sarah@example.com',
        'first_name': 'Sarah',
        'last_name': 'Wilson',
        'password': 'test123456',
        'bio': 'High school math teacher turned edtech consultant. Passionate about making quality education accessible to everyone through technology and innovative teaching methods.',
        'phone': '+1-555-0105',
        'location': 'Chicago, IL',
        'website': 'https://sarahwilsonedu.com',
        'is_organizer': False,
    },
    {
        'username': 'david_lee',
        'email': 'david@example.com',
        'first_name': 'David',
        'last_name': 'Lee',
        'password': 'test123456',
        'bio': 'Business strategist and startup advisor with expertise in digital transformation, market analysis, and growth hacking. Mentor at several startup accelerators.',
        'phone': '+1-555-0106',
        'location': 'Austin, TX',
        'website': 'https://davidleestrategies.com',
        'is_organizer': False,
    },
]

created_users = []
for ud in users_data:
    user, created = User.objects.get_or_create(
        username=ud['username'],
        defaults={
            'email': ud['email'],
            'first_name': ud['first_name'],
            'last_name': ud['last_name'],
        }
    )
    if created:
        user.set_password(ud['password'])
        user.save()
    profile = user.profile
    profile.bio = ud['bio']
    profile.phone = ud['phone']
    profile.location = ud['location']
    profile.website = ud['website']
    profile.is_organizer = ud['is_organizer']
    profile.save()
    created_users.append(user)

jane = User.objects.get(username='jane_smith')
mike = User.objects.get(username='mike_johnson')
emma = User.objects.get(username='emma_davis')
alex = User.objects.get(username='alex_brown')
sarah = User.objects.get(username='sarah_wilson')
david = User.objects.get(username='david_lee')

print(f"  Created/updated {len(created_users)} users")

# ============================================================
# 2. CREATE 8 MORE EVENTS (total 12)
# ============================================================
tech_cat = Category.objects.get(slug='technology')
business_cat = Category.objects.get(slug='business')
wellness_cat = Category.objects.get(slug='health-wellness')
arts_cat = Category.objects.get(slug='arts-culture')
edu_cat = Category.objects.get(slug='education')

# Existing speakers
speaker_sarah_johnson = Speaker.objects.get(id=1)
speaker_mark_williams = Speaker.objects.get(id=2)
speaker_emily_chen = Speaker.objects.get(id=3)

# ============================================================
# 3. CREATE 6 NEW SPEAKERS
# ============================================================
new_speakers_data = [
    {'name': 'Dr. James Wilson', 'bio': 'Leading AI researcher with over 15 years of experience in machine learning and natural language processing. PhD from MIT, published 50+ papers in top-tier conferences.', 'email': 'jwilson@airesearch.edu', 'expertise': 'AI Research'},
    {'name': 'Lisa Chen', 'bio': 'Award-winning marketing strategist who has helped over 100 startups scale their digital presence. Expert in SEO, content marketing, and social media strategy.', 'email': 'lchen@marketingsolutions.com', 'expertise': 'Marketing Strategy'},
    {'name': 'Robert Taylor', 'bio': 'Certified mindfulness coach and meditation teacher with 20 years of practice. Founder of Mindful Living Institute and author of three books on wellness.', 'email': 'rtaylor@mindfulness.org', 'expertise': 'Mindfulness Coach'},
    {'name': 'Anna Martinez', 'bio': 'Professional photographer and visual artist specializing in urban landscapes and street photography. Work featured in National Geographic and The New York Times.', 'email': 'anna@martinezphotography.com', 'expertise': 'Photography'},
    {'name': 'Prof. David Kim', 'bio': 'Professor of Computer Science at Stanford, specializing in data science and big data analytics. Author of the bestselling textbook "Data Science in Practice".', 'email': 'dkim@stanford.edu', 'expertise': 'Data Science'},
    {'name': 'Rachel Green', 'bio': 'Venture capitalist and founder of Green Ventures, a seed-stage fund that has invested in 50+ successful startups. Expert in fundraising, pitch decks, and go-to-market strategy.', 'email': 'rachel@greenventures.com', 'expertise': 'Startup Funding'},
]

new_speakers = []
for sd in new_speakers_data:
    speaker, created = Speaker.objects.get_or_create(
        name=sd['name'],
        defaults={
            'bio': sd['bio'],
            'email': sd['email'],
            'expertise': sd['expertise'],
        }
    )
    new_speakers.append(speaker)

dr_james_wilson = new_speakers[0]
lisa_chen = new_speakers[1]
robert_taylor = new_speakers[2]
anna_martinez = new_speakers[3]
prof_david_kim = new_speakers[4]
rachel_green = new_speakers[5]

print(f"  Created/updated {len(new_speakers)} speakers")

# ============================================================
# NEW EVENTS
# ============================================================
new_events_data = [
    {
        'title': 'Tech Conference 2026',
        'description': 'The premier technology conference of the year featuring keynote speeches, hands-on workshops, and networking opportunities. Topics include AI, cloud computing, cybersecurity, and software development best practices. Join industry leaders and innovators for three days of learning and collaboration.',
        'short_description': 'Premier tech conference with industry leaders and hands-on workshops',
        'category': tech_cat,
        'event_type': 'hybrid',
        'start_date': now + datetime.timedelta(days=30),
        'end_date': now + datetime.timedelta(days=32),
        'venue': 'Moscone Center, San Francisco, CA',
        'online_link': 'https://zoom.us/j/techconf2026',
        'max_capacity': 1000,
        'registration_deadline': now + datetime.timedelta(days=25),
        'status': 'published',
        'organizer': jane,
        'speakers': [dr_james_wilson, lisa_chen],
        'sessions': [
            {'title': 'Keynote: The Future of AI', 'speaker': dr_james_wilson, 'start_offset_days': 0, 'start_hour': 9, 'duration_hours': 1.5, 'description': 'Opening keynote exploring the latest breakthroughs in artificial intelligence and what they mean for businesses and society.', 'order': 1},
            {'title': 'Workshop: Cloud Migration Strategies', 'speaker': lisa_chen, 'start_offset_days': 0, 'start_hour': 11, 'duration_hours': 2, 'description': 'Hands-on workshop covering best practices for migrating enterprise applications to the cloud.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Early Bird', 'description': 'Early bird pricing - limited availability', 'price': 149.00, 'quantity': 200, 'max_per_order': 4},
            {'name': 'General Admission', 'description': 'Full conference access', 'price': 299.00, 'quantity': 600, 'max_per_order': 5},
            {'name': 'Student', 'description': 'Valid student ID required', 'price': 99.00, 'quantity': 100, 'max_per_order': 2},
        ],
    },
    {
        'title': 'Mindfulness Meditation Retreat',
        'description': 'Escape the hustle and bustle of daily life with our weekend mindfulness retreat. Guided meditation sessions, yoga classes, nature walks, and healthy plant-based meals. Perfect for beginners and experienced practitioners alike. Recharge your mind, body, and soul.',
        'short_description': 'Weekend retreat for mindfulness, meditation, and rejuvenation',
        'category': wellness_cat,
        'event_type': 'in_person',
        'start_date': now + datetime.timedelta(days=7),
        'end_date': now + datetime.timedelta(days=9),
        'venue': 'Serenity Mountain Resort, Boulder, CO',
        'online_link': '',
        'max_capacity': 50,
        'registration_deadline': now + datetime.timedelta(days=5),
        'status': 'published',
        'organizer': emma,
        'speakers': [robert_taylor],
        'sessions': [
            {'title': 'Morning Meditation & Breathwork', 'speaker': robert_taylor, 'start_offset_days': 0, 'start_hour': 7, 'duration_hours': 1.5, 'description': 'Start your day with guided meditation and pranayama breathing techniques.', 'order': 1},
            {'title': 'Mindful Movement & Yoga', 'speaker': robert_taylor, 'start_offset_days': 0, 'start_hour': 9, 'duration_hours': 2, 'description': 'Gentle yoga flow combined with mindfulness practices.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Full Weekend Pass', 'description': 'Includes accommodation, meals, and all sessions', 'price': 599.00, 'quantity': 50, 'max_per_order': 2},
            {'name': 'Day Pass', 'description': 'Access to daily sessions (meals included, no accommodation)', 'price': 199.00, 'quantity': 20, 'max_per_order': 3},
        ],
    },
    {
        'title': 'Digital Marketing Bootcamp',
        'description': 'An intensive three-day bootcamp covering everything you need to know about digital marketing in 2026. From SEO and content marketing to social media advertising and email campaigns, this bootcamp provides practical skills you can apply immediately to grow your business.',
        'short_description': 'Intensive bootcamp covering SEO, social media, and content marketing',
        'category': business_cat,
        'event_type': 'online',
        'start_date': now + datetime.timedelta(days=14),
        'end_date': now + datetime.timedelta(days=16),
        'venue': '',
        'online_link': 'https://zoom.us/j/dmbootcamp2026',
        'max_capacity': 200,
        'registration_deadline': now + datetime.timedelta(days=12),
        'status': 'published',
        'organizer': jane,
        'speakers': [lisa_chen, speaker_mark_williams],
        'sessions': [
            {'title': 'SEO Mastery: Ranking in 2026', 'speaker': lisa_chen, 'start_offset_days': 0, 'start_hour': 10, 'duration_hours': 2, 'description': 'Learn the latest SEO strategies, including AI-driven content optimization and technical SEO.', 'order': 1},
            {'title': 'Social Media Advertising Playbook', 'speaker': speaker_mark_williams, 'start_offset_days': 0, 'start_hour': 14, 'duration_hours': 2, 'description': 'Deep dive into Facebook, Instagram, LinkedIn, and TikTok advertising strategies.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Standard Pass', 'description': 'Full bootcamp access', 'price': 199.00, 'quantity': 200, 'max_per_order': 3},
        ],
    },
    {
        'title': 'Photography Exhibition: Urban Landscapes',
        'description': 'A stunning exhibition showcasing urban landscape photography from around the world. Featuring the work of acclaimed photographer Anna Martinez, this exhibition captures the beauty and complexity of city life through a unique artistic lens. The exhibition includes a guided tour and Q&A session with the artist.',
        'short_description': 'Exhibition of urban landscape photography by Anna Martinez',
        'category': arts_cat,
        'event_type': 'in_person',
        'start_date': now - datetime.timedelta(days=15),
        'end_date': now - datetime.timedelta(days=13),
        'venue': 'Metropolitan Gallery of Art, New York, NY',
        'online_link': '',
        'max_capacity': 300,
        'registration_deadline': now - datetime.timedelta(days=17),
        'status': 'completed',
        'organizer': admin,
        'speakers': [anna_martinez],
        'sessions': [
            {'title': 'Artist Talk: Behind the Lens', 'speaker': anna_martinez, 'start_offset_days': 0, 'start_hour': 18, 'duration_hours': 1.5, 'description': 'Anna Martinez discusses her creative process, techniques, and the stories behind her photographs.', 'order': 1},
            {'title': 'Guided Exhibition Tour', 'speaker': anna_martinez, 'start_offset_days': 1, 'start_hour': 14, 'duration_hours': 1, 'description': 'A guided walkthrough of the exhibition with commentary from the artist.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'General Admission', 'description': 'Entry to the exhibition', 'price': 25.00, 'quantity': 300, 'max_per_order': 5},
            {'name': 'VIP Experience', 'description': 'Includes private tour and signed print', 'price': 75.00, 'quantity': 50, 'max_per_order': 2},
        ],
    },
    {
        'title': 'Python for Data Science',
        'description': 'A comprehensive workshop series on using Python for data science and analytics. Covers pandas, numpy, matplotlib, scikit-learn, and introduction to deep learning with TensorFlow. Hands-on exercises with real-world datasets. Suitable for beginners with basic programming knowledge.',
        'short_description': 'Hands-on workshop on Python for data science and machine learning',
        'category': edu_cat,
        'event_type': 'online',
        'start_date': now + datetime.timedelta(days=21),
        'end_date': now + datetime.timedelta(days=23),
        'venue': '',
        'online_link': 'https://zoom.us/j/pythondatascience',
        'max_capacity': 150,
        'registration_deadline': now + datetime.timedelta(days=19),
        'status': 'published',
        'organizer': mike,
        'speakers': [prof_david_kim, speaker_emily_chen],
        'sessions': [
            {'title': 'Data Wrangling with Pandas', 'speaker': prof_david_kim, 'start_offset_days': 0, 'start_hour': 10, 'duration_hours': 3, 'description': 'Learn data cleaning, transformation, and analysis using pandas DataFrames.', 'order': 1},
            {'title': 'Machine Learning with scikit-learn', 'speaker': speaker_emily_chen, 'start_offset_days': 1, 'start_hour': 10, 'duration_hours': 3, 'description': 'Build and evaluate machine learning models using scikit-learn.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Workshop Pass', 'description': 'Access to all workshop sessions and materials', 'price': 149.00, 'quantity': 150, 'max_per_order': 3},
            {'name': 'Student Pass', 'description': 'Discounted rate for students', 'price': 49.00, 'quantity': 50, 'max_per_order': 2},
        ],
    },
    {
        'title': 'Startup Pitch Competition',
        'description': 'Watch the most promising startups pitch their ideas to a panel of top-tier investors and industry experts. Network with founders, investors, and mentors. Cash prizes and investment opportunities for the winners. Refreshments and networking reception included.',
        'short_description': 'Startups compete for prizes and investment opportunities',
        'category': business_cat,
        'event_type': 'in_person',
        'start_date': now + datetime.timedelta(days=5),
        'end_date': now + datetime.timedelta(days=5),
        'venue': 'Innovation Hub, Austin, TX',
        'online_link': '',
        'max_capacity': 100,
        'registration_deadline': now + datetime.timedelta(days=3),
        'status': 'published',
        'organizer': admin,
        'speakers': [rachel_green, speaker_mark_williams],
        'sessions': [
            {'title': 'Opening Remarks & Pitch Round 1', 'speaker': rachel_green, 'start_offset_days': 0, 'start_hour': 9, 'duration_hours': 2, 'description': 'Welcome address followed by the first round of startup pitches.', 'order': 1},
            {'title': 'Final Round & Awards Ceremony', 'speaker': rachel_green, 'start_offset_days': 0, 'start_hour': 14, 'duration_hours': 2, 'description': 'Finalists pitch again and winners are announced.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'General Admission', 'description': 'Access to all pitches and networking reception', 'price': 50.00, 'quantity': 100, 'max_per_order': 4},
            {'name': 'Investor Pass', 'description': 'Includes priority seating and exclusive investor networking', 'price': 150.00, 'quantity': 20, 'max_per_order': 2},
        ],
    },
    {
        'title': 'Yoga in the Park',
        'description': 'A community yoga event held in Central Park. Suitable for all skill levels from complete beginners to advanced practitioners. Bring your own mat and water. Sessions led by certified instructors. Enjoy the fresh air and connect with fellow yoga enthusiasts.',
        'short_description': 'Community yoga session in the park for all skill levels',
        'category': wellness_cat,
        'event_type': 'in_person',
        'start_date': now - datetime.timedelta(days=20),
        'end_date': now - datetime.timedelta(days=20),
        'venue': 'Central Park, New York, NY (Sheep Meadow)',
        'online_link': '',
        'max_capacity': 200,
        'registration_deadline': now - datetime.timedelta(days=22),
        'status': 'completed',
        'organizer': emma,
        'speakers': [robert_taylor],
        'sessions': [
            {'title': 'Sunrise Yoga Flow', 'speaker': robert_taylor, 'start_offset_days': 0, 'start_hour': 6, 'duration_hours': 1.5, 'description': 'Energizing morning yoga flow to start your day.', 'order': 1},
            {'title': 'Mindfulness & Relaxation', 'speaker': robert_taylor, 'start_offset_days': 0, 'start_hour': 8, 'duration_hours': 1, 'description': 'Guided relaxation and meditation session.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Free Registration', 'description': 'Free community event - register to reserve your spot', 'price': 0.00, 'quantity': 200, 'max_per_order': 3},
        ],
    },
    {
        'title': 'AI Ethics Roundtable',
        'description': 'An important discussion on the ethical implications of artificial intelligence. Topics include bias in AI systems, privacy concerns, job displacement, and the need for regulation. Panel of experts from academia, industry, and policy-making will share their perspectives and take questions from the audience.',
        'short_description': 'Panel discussion on ethical implications of artificial intelligence',
        'category': tech_cat,
        'event_type': 'online',
        'start_date': now + datetime.timedelta(days=10),
        'end_date': now + datetime.timedelta(days=10),
        'venue': '',
        'online_link': 'https://zoom.us/j/aiethics2026',
        'max_capacity': 500,
        'registration_deadline': now + datetime.timedelta(days=8),
        'status': 'published',
        'organizer': mike,
        'speakers': [dr_james_wilson, speaker_sarah_johnson],
        'sessions': [
            {'title': 'Panel: The State of AI Ethics', 'speaker': dr_james_wilson, 'start_offset_days': 0, 'start_hour': 14, 'duration_hours': 2, 'description': 'Panel discussion featuring leading voices in AI ethics.', 'order': 1},
            {'title': 'Q&A and Open Discussion', 'speaker': speaker_sarah_johnson, 'start_offset_days': 0, 'start_hour': 16, 'duration_hours': 1, 'description': 'Audience Q&A session with the panelists.', 'order': 2},
        ],
        'ticket_types': [
            {'name': 'Free Registration', 'description': 'Free online event', 'price': 0.00, 'quantity': 500, 'max_per_order': 5},
        ],
    },
]

created_events = []
for ed in new_events_data:
    speakers_list = ed.pop('speakers')
    sessions_list = ed.pop('sessions')
    ticket_types_list = ed.pop('ticket_types')

    event, created = Event.objects.get_or_create(
        title=ed['title'],
        defaults=ed,
    )
    # If event already existed, update fields
    if not created:
        for key, value in ed.items():
            setattr(event, key, value)
        event.save()

    event.speakers.set(speakers_list)

    # Create sessions
    for sd in sessions_list:
        session_start = sd['start_offset_start'] if 'start_offset_start' in sd else (
            event.start_date + datetime.timedelta(days=sd['start_offset_days'], hours=sd['start_hour'] - (event.start_date + datetime.timedelta(days=sd['start_offset_days'])).hour)
        )
        # More reliable: create datetime directly
        base = event.start_date + datetime.timedelta(days=sd['start_offset_days'])
        session_start = base.replace(hour=int(sd['start_hour']), minute=0, second=0, microsecond=0)
        session_end = session_start + datetime.timedelta(hours=sd['duration_hours'])

        EventSession.objects.get_or_create(
            event=event,
            title=sd['title'],
            defaults={
                'speaker': sd['speaker'],
                'start_time': session_start,
                'end_time': session_end,
                'description': sd['description'],
                'order': sd['order'],
            }
        )

    # Create ticket types
    for td in ticket_types_list:
        TicketType.objects.get_or_create(
            event=event,
            name=td['name'],
            defaults={
                'description': td['description'],
                'price': td['price'],
                'quantity': td['quantity'],
                'max_per_order': td['max_per_order'],
                'is_active': True,
            }
        )

    created_events.append(event)

# Re-fetch events for easy reference
event_tech_conf = Event.objects.get(title='Tech Conference 2026')
event_mindfulness = Event.objects.get(title='Mindfulness Meditation Retreat')
event_marketing = Event.objects.get(title='Digital Marketing Bootcamp')
event_photo_exh = Event.objects.get(title='Photography Exhibition: Urban Landscapes')
event_python_ds = Event.objects.get(title='Python for Data Science')
event_startup = Event.objects.get(title='Startup Pitch Competition')
event_yoga = Event.objects.get(title='Yoga in the Park')
event_ai_ethics = Event.objects.get(title='AI Ethics Roundtable')

print(f"  Created/updated {len(created_events)} events")

# ============================================================
# 6. CREATE 8 BOOKINGS
# ============================================================
# Fetch ticket types
tt_tech_early = TicketType.objects.get(event=event_tech_conf, name='Early Bird')
tt_tech_general = TicketType.objects.get(event=event_tech_conf, name='General Admission')
tt_mindfulness_full = TicketType.objects.get(event=event_mindfulness, name='Full Weekend Pass')
tt_photo_general = TicketType.objects.get(event=event_photo_exh, name='General Admission')
tt_python_pass = TicketType.objects.get(event=event_python_ds, name='Workshop Pass')
tt_startup_general = TicketType.objects.get(event=event_startup, name='General Admission')
tt_yoga_free = TicketType.objects.get(event=event_yoga, name='Free Registration')
tt_ai_free = TicketType.objects.get(event=event_ai_ethics, name='Free Registration')

bookings_data = [
    {'user': jane, 'event': event_tech_conf, 'ticket_type': tt_tech_early, 'quantity': 1, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': False, 'notes': 'Looking forward to speaking'},
    {'user': mike, 'event': event_tech_conf, 'ticket_type': tt_tech_general, 'quantity': 2, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': False, 'notes': 'Bringing a colleague'},
    {'user': emma, 'event': event_mindfulness, 'ticket_type': tt_mindfulness_full, 'quantity': 1, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': False, 'notes': ''},
    {'user': alex, 'event': event_photo_exh, 'ticket_type': tt_photo_general, 'quantity': 1, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': True, 'notes': 'Great exhibition'},
    {'user': sarah, 'event': event_python_ds, 'ticket_type': tt_python_pass, 'quantity': 1, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': False, 'notes': ''},
    {'user': david, 'event': event_startup, 'ticket_type': tt_startup_general, 'quantity': 3, 'status': 'cancelled', 'payment_status': 'refunded', 'checked_in': False, 'notes': 'Schedule conflict'},
    {'user': mike, 'event': event_yoga, 'ticket_type': tt_yoga_free, 'quantity': 2, 'status': 'confirmed', 'payment_status': 'paid', 'checked_in': True, 'notes': 'Brought a friend'},
    {'user': alex, 'event': event_ai_ethics, 'ticket_type': tt_ai_free, 'quantity': 1, 'status': 'confirmed', 'payment_status': 'unpaid', 'checked_in': False, 'notes': ''},
]

created_bookings = []
for bd in bookings_data:
    booking, created = Booking.objects.get_or_create(
        user=bd['user'],
        event=bd['event'],
        ticket_type=bd['ticket_type'],
        quantity=bd['quantity'],
        defaults={
            'status': bd['status'],
            'payment_status': bd['payment_status'],
            'checked_in': bd['checked_in'],
            'notes': bd['notes'],
        }
    )
    if not created:
        for key, value in bd.items():
            setattr(booking, key, value)
        booking.save()
    created_bookings.append(booking)

print(f"  Created/updated {len(created_bookings)} bookings")

# ============================================================
# 7. CREATE 5 PAYMENTS
# ============================================================
payments_data = [
    {'booking': created_bookings[0], 'amount': 149.00, 'payment_method': 'stripe', 'transaction_id': 'pi_tech_jane_001', 'status': 'completed'},
    {'booking': created_bookings[1], 'amount': 598.00, 'payment_method': 'paypal', 'transaction_id': 'pp_tech_mike_002', 'status': 'completed'},
    {'booking': created_bookings[2], 'amount': 599.00, 'payment_method': 'stripe', 'transaction_id': 'pi_mind_emma_003', 'status': 'completed'},
    {'booking': created_bookings[3], 'amount': 25.00, 'payment_method': 'stripe', 'transaction_id': 'pi_photo_alex_004', 'status': 'completed'},
    {'booking': created_bookings[4], 'amount': 149.00, 'payment_method': 'paypal', 'transaction_id': 'pp_py_sarah_005', 'status': 'completed'},
]

for pd in payments_data:
    Payment.objects.get_or_create(
        booking=pd['booking'],
        transaction_id=pd['transaction_id'],
        defaults={
            'amount': pd['amount'],
            'payment_method': pd['payment_method'],
            'status': pd['status'],
        }
    )

print(f"  Created/updated {len(payments_data)} payments")

# ============================================================
# 8. CREATE 2 MORE FORUMS (total 5)
# ============================================================
forums_data = [
    {'title': 'Introduce Yourself', 'description': 'New to the community? Introduce yourself here and tell us about your interests!', 'icon': 'person', 'created_by': admin, 'order': 4},
    {'title': 'Jobs & Opportunities', 'description': 'Share job openings, freelance opportunities, and collaboration requests.', 'icon': 'briefcase', 'created_by': admin, 'order': 5},
]

existing_forums = {f.title: f for f in Forum.objects.all()}
for fd in forums_data:
    if fd['title'] not in existing_forums:
        Forum.objects.create(**fd)

print(f"  Created/updated {len(forums_data)} forums")

# Re-fetch forums
forum_general = Forum.objects.get(slug='general-discussion')
forum_events = Forum.objects.get(slug='events-meetups')
forum_feedback = Forum.objects.get(slug='feedback-suggestions')
forum_introduce = Forum.objects.get(slug='introduce-yourself')
forum_jobs = Forum.objects.get(slug='jobs-opportunities')

# ============================================================
# 9. CREATE 6 DISCUSSIONS
# ============================================================
discussions_data = [
    {
        'forum': forum_general,
        'title': 'Welcome to the Community!',
        'content': 'Welcome everyone to our community hub! This is the place to connect, share ideas, and collaborate. We are excited to have you here. Please take a moment to read our community guidelines and introduce yourself in the Introduce Yourself thread.',
        'author': admin,
        'is_pinned': True,
        'views': 245,
    },
    {
        'forum': forum_events,
        'title': "Who's attending the AI Summit?",
        'content': 'The Future of AI Summit is coming up next month and I am really excited about it. Who else is planning to attend? Would love to connect with fellow attendees beforehand and maybe organize a meetup.',
        'author': mike,
        'is_pinned': False,
        'views': 89,
    },
    {
        'forum': forum_events,
        'title': 'Great networking event last night!',
        'content': 'Just wanted to say thank you to everyone who came to the Startup Networking Night. The energy was amazing and I made some great connections. Looking forward to the next one already!',
        'author': david,
        'is_pinned': False,
        'views': 67,
    },
    {
        'forum': forum_introduce,
        'title': 'Introducing myself - new member',
        'content': 'Hi everyone! My name is Alex and I am a graphic designer based in New York. I work mostly in digital art and photography. Joined this community to meet like-minded creatives and learn about upcoming art events. Happy to be here!',
        'author': alex,
        'is_pinned': False,
        'views': 34,
    },
    {
        'forum': forum_jobs,
        'title': 'Looking for a python mentor',
        'content': 'I am a beginner in Python and data science and I am looking for someone who could mentor me. I am particularly interested in data analysis and machine learning. Happy to compensate for your time. Please DM me if interested.',
        'author': sarah,
        'is_pinned': False,
        'views': 56,
    },
    {
        'forum': forum_feedback,
        'title': 'Website feedback thread',
        'content': 'We would love to hear your thoughts on the new website design. What features do you like? What could be improved? Your feedback helps us make this platform better for everyone.',
        'author': admin,
        'is_pinned': False,
        'views': 112,
    },
]

existing_discussions = {(d.forum_id, d.title): d for d in Discussion.objects.all()}
for dd in discussions_data:
    key = (dd['forum'].id, dd['title'])
    if key not in existing_discussions:
        Discussion.objects.create(**dd)

print(f"  Created/updated {len(discussions_data)} discussions")

# Re-fetch discussions
disc_welcome = Discussion.objects.get(forum=forum_general, title='Welcome to the Community!')
disc_ai_summit = Discussion.objects.get(forum=forum_events, title="Who's attending the AI Summit?")
disc_networking = Discussion.objects.get(forum=forum_events, title='Great networking event last night!')
disc_intro = Discussion.objects.get(forum=forum_introduce, title='Introducing myself - new member')
disc_mentor = Discussion.objects.get(forum=forum_jobs, title='Looking for a python mentor')
disc_feedback = Discussion.objects.get(forum=forum_feedback, title='Website feedback thread')

# ============================================================
# 10. CREATE 10 COMMENTS
# ============================================================
comments_data = [
    {'discussion': disc_welcome, 'author': jane, 'content': 'Thank you for the warm welcome! Excited to be part of this community and looking forward to organizing great events for everyone.'},
    {'discussion': disc_welcome, 'author': mike, 'content': 'Great to be here! This community has so much potential for networking and learning.'},
    {'discussion': disc_ai_summit, 'author': jane, 'content': 'I will be there as one of the organizers! Happy to help anyone with questions about the event.'},
    {'discussion': disc_ai_summit, 'author': sarah, 'content': 'Count me in! I have been following AI developments closely and this summit looks incredible.'},
    {'discussion': disc_networking, 'author': mike, 'content': 'It was such a great evening! Made some really valuable connections. The startup pitches were impressive.'},
    {'discussion': disc_networking, 'author': emma, 'content': 'Sorry I missed it! Hope there will be another one soon.'},
    {'discussion': disc_intro, 'author': admin, 'content': 'Welcome Alex! Your photography work sounds amazing. Make sure to check out the Arts & Culture events.'},
    {'discussion': disc_intro, 'author': emma, 'content': 'Welcome to the community, Alex! Would love to see some of your work.'},
    {'discussion': disc_mentor, 'author': david, 'content': 'I can help with Python basics. Feel free to reach out! I have been working with Python for about 5 years now.'},
    {'discussion': disc_feedback, 'author': alex, 'content': 'The website looks great! Would love to see a dark mode option and maybe a calendar view for events.'},
]

for cd in comments_data:
    Comment.objects.get_or_create(
        discussion=cd['discussion'],
        author=cd['author'],
        content=cd['content'],
    )

print(f"  Created/updated {len(comments_data)} comments")

# ============================================================
# 11. CREATE 3 MORE GROUPS (total 5)
# ============================================================
groups_data = [
    {
        'name': 'Wellness Warriors',
        'description': 'A supportive community focused on health, wellness, and mindful living. Share tips, participate in challenges, and connect with others on their wellness journey. Open to all levels of experience.',
        'created_by': emma,
        'is_public': True,
        'members': [emma, jane, mike, sarah],
    },
    {
        'name': 'Creative Collective',
        'description': 'A group for artists, designers, photographers, and creative professionals to share work, collaborate on projects, and find inspiration. Regular meetups and critique sessions.',
        'created_by': alex,
        'is_public': True,
        'members': [alex, admin, david, emma],
    },
    {
        'name': 'Data Science Study Group',
        'description': 'Study group for anyone interested in data science, machine learning, and AI. We share resources, work on projects together, and prepare for interviews. All skill levels welcome.',
        'created_by': sarah,
        'is_public': True,
        'members': [sarah, mike, david, jane],
    },
]

existing_groups = {g.name for g in Group.objects.all()}
for gd in groups_data:
    members = gd.pop('members')
    if gd['name'] not in existing_groups:
        group = Group.objects.create(**gd)
        group.members.set(members)
    else:
        group = Group.objects.get(name=gd['name'])
        group.members.set(members)

print(f"  Created/updated {len(groups_data)} groups")

# ============================================================
# 12. CREATE 2 MORE ANNOUNCEMENTS (total 3)
# ============================================================
announcements_data = [
    {
        'title': 'New Features Coming Soon',
        'content': 'We are excited to announce several new features coming to the platform over the next few weeks! These include a new calendar view for events, improved search functionality, and a revamped notification system. Stay tuned for updates!',
        'created_by': admin,
        'is_active': True,
        'expires_at': now + datetime.timedelta(days=30),
    },
    {
        'title': 'Community Guidelines Reminder',
        'content': 'A friendly reminder to review our community guidelines. Please keep discussions respectful, avoid spam, and report any inappropriate content. Together we can maintain a positive and welcoming environment for everyone.',
        'created_by': admin,
        'is_active': True,
        'expires_at': None,
    },
]

for ad in announcements_data:
    Announcement.objects.get_or_create(
        title=ad['title'],
        defaults=ad,
    )

print(f"  Created/updated {len(announcements_data)} announcements")

# ============================================================
# 13. CREATE 5 NOTIFICATIONS
# ============================================================
notifications_data = [
    {
        'user': jane,
        'title': 'Welcome to the Platform!',
        'message': 'Welcome to the community platform, Jane! Start by exploring upcoming events and introducing yourself in the forums.',
        'notification_type': 'system',
        'link': '/community/forums/',
    },
    {
        'user': mike,
        'title': 'Event Reminder: AI Ethics Roundtable',
        'message': 'Reminder: The AI Ethics Roundtable is happening in 10 days. You have registered for this event.',
        'notification_type': 'event_reminder',
        'link': '/events/ai-ethics-roundtable/',
    },
    {
        'user': emma,
        'title': 'Booking Confirmed: Mindfulness Retreat',
        'message': 'Your booking for the Mindfulness Meditation Retreat has been confirmed. We look forward to seeing you there!',
        'notification_type': 'booking_confirmation',
        'link': '/bookings/',
    },
    {
        'user': alex,
        'title': 'New Reply to Your Introduction',
        'message': 'Admin replied to your introduction post in the Introduce Yourself forum.',
        'notification_type': 'forum_reply',
        'link': '/community/forum/introduce-yourself/',
    },
    {
        'user': david,
        'title': 'Group Invitation: Networking Circle',
        'message': 'You have been invited to join the Networking Circle group. Connect with other professionals in your field.',
        'notification_type': 'group_invite',
        'link': '/community/groups/networking-circle/',
    },
]

for nd in notifications_data:
    Notification.objects.get_or_create(
        user=nd['user'],
        title=nd['title'],
        defaults={
            'message': nd['message'],
            'notification_type': nd['notification_type'],
            'link': nd['link'],
        }
    )

print(f"  Created/updated {len(notifications_data)} notifications")

# ============================================================
# 14. CREATE 4 MESSAGES
# ============================================================
messages_data = [
    {
        'sender': jane,
        'recipient': mike,
        'subject': 'Collaboration on Tech Conference',
        'body': 'Hi Mike, I saw you registered for the Tech Conference 2026. I am one of the organizers and would love to discuss potential collaboration opportunities. Would you be available for a quick call this week?',
        'is_read': True,
    },
    {
        'sender': emma,
        'recipient': jane,
        'subject': 'Wellness workshop at your conference',
        'body': 'Hi Jane! I was thinking it would be great to have a mini wellness session at the Tech Conference. A 15-minute meditation break could really help attendees recharge. Let me know what you think!',
        'is_read': True,
    },
    {
        'sender': sarah,
        'recipient': david,
        'subject': 'Python mentorship',
        'body': 'Hi David, I saw your offer to help with Python on the forum. I would really appreciate some guidance on data analysis projects. Are you free this weekend for a quick chat?',
        'is_read': False,
    },
    {
        'sender': admin,
        'recipient': alex,
        'subject': 'Featured artist opportunity',
        'body': 'Hi Alex, we loved your profile and photography work. We would like to feature you as our artist of the month. Could you send us a portfolio of your urban landscape work?',
        'is_read': False,
    },
]

for md in messages_data:
    Message.objects.get_or_create(
        sender=md['sender'],
        recipient=md['recipient'],
        subject=md['subject'],
        defaults={
            'body': md['body'],
            'is_read': md['is_read'],
        }
    )

print(f"  Created/updated {len(messages_data)} messages")

# ============================================================
# SUMMARY
# ============================================================
print("\n=== SEED DATA SUMMARY ===")
print(f"  Users:              {User.objects.count()}")
print(f"  Profiles:           {Profile.objects.count()}")
print(f"  Categories:         {Category.objects.count()}")
print(f"  Speakers:           {Speaker.objects.count()}")
print(f"  Events:             {Event.objects.count()}")
print(f"  Event Sessions:     {EventSession.objects.count()}")
print(f"  Ticket Types:       {TicketType.objects.count()}")
print(f"  Bookings:           {Booking.objects.count()}")
print(f"  Payments:           {Payment.objects.count()}")
print(f"  Forums:             {Forum.objects.count()}")
print(f"  Discussions:        {Discussion.objects.count()}")
print(f"  Comments:           {Comment.objects.count()}")
print(f"  Groups:             {Group.objects.count()}")
print(f"  Announcements:      {Announcement.objects.count()}")
print(f"  Notifications:      {Notification.objects.count()}")
print(f"  Messages:           {Message.objects.count()}")
print("\nSeed data created successfully!")
