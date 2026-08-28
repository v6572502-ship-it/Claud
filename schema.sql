-- Автопомощник AI — схема единого источника правды (MVP-срез карты проекта).
-- Урезано до таблиц, нужных для одной вертикали: авто -> запчасть -> контент -> цена.

CREATE TABLE cars (
    id SERIAL PRIMARY KEY,
    brand TEXT NOT NULL,
    country TEXT,
    logo_url TEXT,
    is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE models (
    id SERIAL PRIMARY KEY,
    car_id INTEGER NOT NULL REFERENCES cars(id),
    name TEXT NOT NULL,
    generation TEXT,
    start_year INTEGER,
    end_year INTEGER,
    body_type TEXT
);

CREATE TABLE engines (
    id SERIAL PRIMARY KEY,
    model_id INTEGER NOT NULL REFERENCES models(id),
    engine_code TEXT,
    volume NUMERIC(3,1),
    fuel_type TEXT,
    power_hp INTEGER,
    torque_nm INTEGER
);

CREATE TABLE services (
    id SERIAL PRIMARY KEY,
    model_id INTEGER NOT NULL REFERENCES models(id),
    service_type TEXT NOT NULL,      -- напр. 'oil_filter', 'air_filter'
    mileage_from INTEGER,
    description TEXT
);

CREATE TABLE parts_categories (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    slug TEXT NOT NULL UNIQUE,
    icon TEXT,
    parent_id INTEGER REFERENCES parts_categories(id)
);

CREATE TABLE parts (
    id SERIAL PRIMARY KEY,
    category_id INTEGER NOT NULL REFERENCES parts_categories(id),
    oem_number TEXT NOT NULL,
    brand TEXT,
    specs_json JSONB,
    priority INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE part_compatibility (
    id SERIAL PRIMARY KEY,
    part_id INTEGER NOT NULL REFERENCES parts(id),
    model_id INTEGER NOT NULL REFERENCES models(id),
    engine_id INTEGER REFERENCES engines(id),
    gearbox_id INTEGER,
    notes TEXT
);

CREATE TABLE part_analog (
    id SERIAL PRIMARY KEY,
    part_id INTEGER NOT NULL REFERENCES parts(id),
    analog_part_id INTEGER NOT NULL REFERENCES parts(id),
    brand TEXT,
    equivalence TEXT,   -- 'original' | 'oem' | 'aftermarket'
    priority INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE sellers (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    type TEXT,             -- 'marketplace' | 'affiliate_network' | 'own'
    program TEXT,           -- напр. 'yandex_market_partner'
    tracking_domain TEXT,
    active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    part_id INTEGER NOT NULL REFERENCES parts(id),
    seller_id INTEGER NOT NULL REFERENCES sellers(id),
    sku TEXT,
    price NUMERIC(10,2),
    currency TEXT NOT NULL DEFAULT 'RUB',
    availability BOOLEAN NOT NULL DEFAULT TRUE,
    last_update TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE prices_history (
    id SERIAL PRIMARY KEY,
    product_id INTEGER NOT NULL REFERENCES products(id),
    price NUMERIC(10,2) NOT NULL,
    date TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE content_blocks (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    template_key TEXT,          -- напр. 'service_guide'
    status TEXT NOT NULL DEFAULT 'draft',  -- draft | verified | published
    data_json JSONB,
    created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE content_relations (
    id SERIAL PRIMARY KEY,
    content_id INTEGER NOT NULL REFERENCES content_blocks(id),
    related_content_id INTEGER NOT NULL REFERENCES content_blocks(id),
    relation_type TEXT
);

CREATE TABLE keywords (
    id SERIAL PRIMARY KEY,
    keyword TEXT NOT NULL,
    search_volume INTEGER,
    intent TEXT
);

CREATE TABLE clusters (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    topic_id INTEGER,
    priority INTEGER NOT NULL DEFAULT 0
);

-- Affiliate-переходы: минимально необходимая аналитика для проверки гипотезы
CREATE TABLE affiliate_clicks (
    id SERIAL PRIMARY KEY,
    content_id INTEGER REFERENCES content_blocks(id),
    product_id INTEGER NOT NULL REFERENCES products(id),
    session_id TEXT,
    clicked_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX idx_models_car_id ON models(car_id);
CREATE INDEX idx_engines_model_id ON engines(model_id);
CREATE INDEX idx_services_model_id ON services(model_id);
CREATE INDEX idx_part_compatibility_model_id ON part_compatibility(model_id);
CREATE INDEX idx_products_part_id ON products(part_id);
CREATE INDEX idx_content_blocks_status ON content_blocks(status);
