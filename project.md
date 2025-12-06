intelxtual/
│
├── backend/
│ ├── core/^
│ │ ├── **init** .py^
│ │ ├── settings.py^
│ │ ├── urls.py^
│ │ ├── wsgi.py^
│ │ ├── asgi.py^
│ │ └── celery.py^
│ │^
│ ├──^ api/
│ │ ├── **ini**^ **t** .py
│ │ ├── admin.py^
│ │ ├── apps.py^
│ │ ├── models.py^
│ │ ├── serializers.py^
│ │ ├── urls.py^
│ │ ├── views.py^
│ │ ├── tests.py^
│ │ └── utils.py^
│ │^
│ ├──^ collectors/
│ │ ├── twitter_service/^
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py^
│ │ │ ├── parser.py^
│ │ │ └── cong.py^
│ │ │^
│ │ ├──^ instagram_service/
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py
│ │ │ ├── parser.py^
│ │ │ └── cong.py^
│ │ │^
│ │ ├──^ youtube_service/
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py^


│ │ │ ├── parser.py
│ │ │ └── cong.py
│ │ │^
│ │ ├──^ reddit_service/
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py^
│ │ │ ├── parser.py^
│ │ │ └── cong.py^
│ │ │^
│ │ ├──^ telegram_service/
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py^
│ │ │ ├── parser.py^
│ │ │ └── cong.py^
│ │ │^
│ │ ├──^ news_service/
│ │ │ ├── **init** .py^
│ │ │ ├── service.py^
│ │ │ ├── tasks.py^
│ │ │ ├── parser.py^
│ │ │ └── cong.py^
│ │ │^
│ │ └──^ blogs_service/
│ │ ├── **init** .py^
│ │ ├── service.py^
│ │ ├── tasks.py^
│ │ ├── parser.py^
│ │ └── cong.py^
│ │^
│ ├──^ pr_ai_engine/
│ │ ├── sentiment_engine/^
│ │ │ ├── **init** .py
│ │ │ ├── model.py^
│ │ │ ├── pipeline.py^
│ │ │ ├── utils.py^
│ │ │ └── predict.py^
│ │ │^
│ │ ├──^ crisis_detector/
│ │ │ ├── **init** .py^


│ │ │ ├── detector.py
│ │ │ ├── rules.py
│ │ │ └── utils.py^
│ │ │^
│ │ ├──^ inuencer_engine/
│ │ │ ├── **init** .py^
│ │ │ ├── graph.py^
│ │ │ ├── scorer.py^
│ │ │ └── utils.py^
│ │ │^
│ │ ├──^ trend_engine/
│ │ │ ├── **init** .py^
│ │ │ ├── detector.py^
│ │ │ ├── pattern.py^
│ │ │ └── utils.py^
│ │ │^
│ │ └──^ competitor_engine/
│ │ ├── **init** .py^
│ │ ├── compare.py^
│ │ ├── score.py^
│ │ └── utils.py^
│ │^
│ ├──^ report_service/
│ │ ├── **init** .py^
│ │ ├── generator.py^
│ │ ├── templates/^
│ │ │ ├── base.html^
│ │ │ └── report.html^
│ │ └── pdf.py^
│ │^
│ ├──^ storage/
│ │ ├── postgres/^
│ │ ├── mongo/^
│ │ ├── elastic/
│ │ └── neo4j/^
│ │^
│ ├──^ static/
│ ├── media/^
│ ├── .env^
│ ├── manage.py^
│ ├── requirements.txt^


│ └── README.md
│
│
├── frontend/
│ ├── dashboard/^
│ │ ├── pages/
│ │ │ ├── index.tsx^
│ │ │ ├── login.tsx^
│ │ │ ├── reports.tsx^
│ │ │ └── insights/^
│ │ │ ├── sentiment.tsx^
│ │ │ ├── crisis.tsx^
│ │ │ └── trends.tsx^
│ │ ├── components/^
│ │ │ ├── Navbar.tsx^
│ │ │ ├── Sidebar.tsx^
│ │ │ ├── Chart.tsx^
│ │ │ └── Loader.tsx^
│ │ ├── lib/^
│ │ │ ├── api.ts^
│ │ │ └── helpers.ts^
│ │ ├── public/^
│ │ ├── styles/^
│ │ │ ├── globals.css^
│ │ └── .env.local^
│ │^
│ ├──^ client_portal/
│ └── ai_chat/^
│^
│
├── .gitignore
├── README.md^
└── LICENSE^

