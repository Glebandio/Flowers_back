--
-- PostgreSQL database dump
--

\restrict l1xeeOmk3cUSu2lXRjwdM7ygFaEF17hbaRMkxEHWjabm3UhI6cFGc43syx0wBYY

-- Dumped from database version 16.14
-- Dumped by pg_dump version 16.14

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

ALTER TABLE IF EXISTS ONLY public.orders_bouquetrequest DROP CONSTRAINT IF EXISTS orders_bouquetrequest_user_id_63c56637_fk_auth_user_id;
ALTER TABLE IF EXISTS ONLY public.orders_bouquetrequest DROP CONSTRAINT IF EXISTS orders_bouquetrequest_product_id_fb108dc5_fk_catalog_product_id;
ALTER TABLE IF EXISTS ONLY public.django_admin_log DROP CONSTRAINT IF EXISTS django_admin_log_user_id_c564eba6_fk_auth_user_id;
ALTER TABLE IF EXISTS ONLY public.django_admin_log DROP CONSTRAINT IF EXISTS django_admin_log_content_type_id_c4bce8eb_fk_django_co;
ALTER TABLE IF EXISTS ONLY public.catalog_product_filter_options DROP CONSTRAINT IF EXISTS catalog_product_filt_product_id_455ecc76_fk_catalog_p;
ALTER TABLE IF EXISTS ONLY public.catalog_product_filter_options DROP CONSTRAINT IF EXISTS catalog_product_filt_filteroption_id_9fba7120_fk_catalog_f;
ALTER TABLE IF EXISTS ONLY public.catalog_product DROP CONSTRAINT IF EXISTS catalog_product_category_id_35bf920b_fk_catalog_category_id;
ALTER TABLE IF EXISTS ONLY public.catalog_product_categories DROP CONSTRAINT IF EXISTS catalog_product_cate_product_id_be67c3f5_fk_catalog_p;
ALTER TABLE IF EXISTS ONLY public.catalog_product_categories DROP CONSTRAINT IF EXISTS catalog_product_cate_category_id_f9457ae1_fk_catalog_c;
ALTER TABLE IF EXISTS ONLY public.catalog_inventoryitem DROP CONSTRAINT IF EXISTS catalog_inventoryitem_product_id_9963d573_fk_catalog_product_id;
ALTER TABLE IF EXISTS ONLY public.catalog_inventoryitem DROP CONSTRAINT IF EXISTS catalog_inventoryite_store_id_1899343e_fk_catalog_s;
ALTER TABLE IF EXISTS ONLY public.catalog_filteroption DROP CONSTRAINT IF EXISTS catalog_filteroption_group_id_c01b71df_fk_catalog_f;
ALTER TABLE IF EXISTS ONLY public.auth_user_user_permissions DROP CONSTRAINT IF EXISTS auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id;
ALTER TABLE IF EXISTS ONLY public.auth_user_user_permissions DROP CONSTRAINT IF EXISTS auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm;
ALTER TABLE IF EXISTS ONLY public.auth_user_groups DROP CONSTRAINT IF EXISTS auth_user_groups_user_id_6a12ed8b_fk_auth_user_id;
ALTER TABLE IF EXISTS ONLY public.auth_user_groups DROP CONSTRAINT IF EXISTS auth_user_groups_group_id_97559544_fk_auth_group_id;
ALTER TABLE IF EXISTS ONLY public.auth_permission DROP CONSTRAINT IF EXISTS auth_permission_content_type_id_2f476e4b_fk_django_co;
ALTER TABLE IF EXISTS ONLY public.auth_group_permissions DROP CONSTRAINT IF EXISTS auth_group_permissions_group_id_b120cbf9_fk_auth_group_id;
ALTER TABLE IF EXISTS ONLY public.auth_group_permissions DROP CONSTRAINT IF EXISTS auth_group_permissio_permission_id_84c5c92e_fk_auth_perm;
ALTER TABLE IF EXISTS ONLY public.analytics_analyticsevent DROP CONSTRAINT IF EXISTS analytics_analyticsevent_user_id_8dae0d56_fk_auth_user_id;
ALTER TABLE IF EXISTS ONLY public.analytics_analyticsevent DROP CONSTRAINT IF EXISTS analytics_analyticse_product_id_cdb32e8a_fk_catalog_p;
DROP INDEX IF EXISTS public.orders_bouquetrequest_user_id_63c56637;
DROP INDEX IF EXISTS public.orders_bouquetrequest_product_id_fb108dc5;
DROP INDEX IF EXISTS public.django_session_session_key_c0390e0f_like;
DROP INDEX IF EXISTS public.django_session_expire_date_a5c62663;
DROP INDEX IF EXISTS public.django_admin_log_user_id_c564eba6;
DROP INDEX IF EXISTS public.django_admin_log_content_type_id_c4bce8eb;
DROP INDEX IF EXISTS public.content_pagecontent_slug_204183a1_like;
DROP INDEX IF EXISTS public.catalog_product_slug_f37848b0_like;
DROP INDEX IF EXISTS public.catalog_product_filter_options_product_id_455ecc76;
DROP INDEX IF EXISTS public.catalog_product_filter_options_filteroption_id_9fba7120;
DROP INDEX IF EXISTS public.catalog_product_category_id_35bf920b;
DROP INDEX IF EXISTS public.catalog_product_categories_product_id_be67c3f5;
DROP INDEX IF EXISTS public.catalog_product_categories_category_id_f9457ae1;
DROP INDEX IF EXISTS public.catalog_inventoryitem_store_id_1899343e;
DROP INDEX IF EXISTS public.catalog_inventoryitem_product_id_9963d573;
DROP INDEX IF EXISTS public.catalog_filteroption_slug_3ee29b65_like;
DROP INDEX IF EXISTS public.catalog_filteroption_slug_3ee29b65;
DROP INDEX IF EXISTS public.catalog_filteroption_group_id_c01b71df;
DROP INDEX IF EXISTS public.catalog_filtergroup_slug_92a0a9fa_like;
DROP INDEX IF EXISTS public.catalog_category_slug_dbf63ad0_like;
DROP INDEX IF EXISTS public.catalog_category_name_fdc3466c_like;
DROP INDEX IF EXISTS public.auth_user_username_6821ab7c_like;
DROP INDEX IF EXISTS public.auth_user_user_permissions_user_id_a95ead1b;
DROP INDEX IF EXISTS public.auth_user_user_permissions_permission_id_1fbb5f2c;
DROP INDEX IF EXISTS public.auth_user_groups_user_id_6a12ed8b;
DROP INDEX IF EXISTS public.auth_user_groups_group_id_97559544;
DROP INDEX IF EXISTS public.auth_permission_content_type_id_2f476e4b;
DROP INDEX IF EXISTS public.auth_group_permissions_permission_id_84c5c92e;
DROP INDEX IF EXISTS public.auth_group_permissions_group_id_b120cbf9;
DROP INDEX IF EXISTS public.auth_group_name_a6ea08ec_like;
DROP INDEX IF EXISTS public.analytics_analyticsevent_user_id_8dae0d56;
DROP INDEX IF EXISTS public.analytics_analyticsevent_product_id_cdb32e8a;
ALTER TABLE IF EXISTS ONLY public.catalog_inventoryitem DROP CONSTRAINT IF EXISTS unique_product_store;
ALTER TABLE IF EXISTS ONLY public.catalog_filteroption DROP CONSTRAINT IF EXISTS unique_filter_option_group_slug;
ALTER TABLE IF EXISTS ONLY public.orders_bouquetrequest DROP CONSTRAINT IF EXISTS orders_bouquetrequest_pkey;
ALTER TABLE IF EXISTS ONLY public.django_session DROP CONSTRAINT IF EXISTS django_session_pkey;
ALTER TABLE IF EXISTS ONLY public.django_migrations DROP CONSTRAINT IF EXISTS django_migrations_pkey;
ALTER TABLE IF EXISTS ONLY public.django_content_type DROP CONSTRAINT IF EXISTS django_content_type_pkey;
ALTER TABLE IF EXISTS ONLY public.django_content_type DROP CONSTRAINT IF EXISTS django_content_type_app_label_model_76bd3d3b_uniq;
ALTER TABLE IF EXISTS ONLY public.django_admin_log DROP CONSTRAINT IF EXISTS django_admin_log_pkey;
ALTER TABLE IF EXISTS ONLY public.content_promoblock DROP CONSTRAINT IF EXISTS content_promoblock_pkey;
ALTER TABLE IF EXISTS ONLY public.content_pagecontent DROP CONSTRAINT IF EXISTS content_pagecontent_slug_key;
ALTER TABLE IF EXISTS ONLY public.content_pagecontent DROP CONSTRAINT IF EXISTS content_pagecontent_pkey;
ALTER TABLE IF EXISTS ONLY public.content_advantage DROP CONSTRAINT IF EXISTS content_advantage_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_storelocation DROP CONSTRAINT IF EXISTS catalog_storelocation_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_product DROP CONSTRAINT IF EXISTS catalog_product_slug_key;
ALTER TABLE IF EXISTS ONLY public.catalog_product DROP CONSTRAINT IF EXISTS catalog_product_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_product_filter_options DROP CONSTRAINT IF EXISTS catalog_product_filter_options_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_product_filter_options DROP CONSTRAINT IF EXISTS catalog_product_filter_o_product_id_filteroption__02bfe2e4_uniq;
ALTER TABLE IF EXISTS ONLY public.catalog_product_categories DROP CONSTRAINT IF EXISTS catalog_product_categories_product_id_category_id_9802d7aa_uniq;
ALTER TABLE IF EXISTS ONLY public.catalog_product_categories DROP CONSTRAINT IF EXISTS catalog_product_categories_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_inventoryitem DROP CONSTRAINT IF EXISTS catalog_inventoryitem_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_filteroption DROP CONSTRAINT IF EXISTS catalog_filteroption_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_filtergroup DROP CONSTRAINT IF EXISTS catalog_filtergroup_slug_key;
ALTER TABLE IF EXISTS ONLY public.catalog_filtergroup DROP CONSTRAINT IF EXISTS catalog_filtergroup_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_category DROP CONSTRAINT IF EXISTS catalog_category_slug_key;
ALTER TABLE IF EXISTS ONLY public.catalog_category DROP CONSTRAINT IF EXISTS catalog_category_pkey;
ALTER TABLE IF EXISTS ONLY public.catalog_category DROP CONSTRAINT IF EXISTS catalog_category_name_key;
ALTER TABLE IF EXISTS ONLY public.auth_user DROP CONSTRAINT IF EXISTS auth_user_username_key;
ALTER TABLE IF EXISTS ONLY public.auth_user_user_permissions DROP CONSTRAINT IF EXISTS auth_user_user_permissions_user_id_permission_id_14a6b632_uniq;
ALTER TABLE IF EXISTS ONLY public.auth_user_user_permissions DROP CONSTRAINT IF EXISTS auth_user_user_permissions_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_user DROP CONSTRAINT IF EXISTS auth_user_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_user_groups DROP CONSTRAINT IF EXISTS auth_user_groups_user_id_group_id_94350c0c_uniq;
ALTER TABLE IF EXISTS ONLY public.auth_user_groups DROP CONSTRAINT IF EXISTS auth_user_groups_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_permission DROP CONSTRAINT IF EXISTS auth_permission_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_permission DROP CONSTRAINT IF EXISTS auth_permission_content_type_id_codename_01ab375a_uniq;
ALTER TABLE IF EXISTS ONLY public.auth_group DROP CONSTRAINT IF EXISTS auth_group_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_group_permissions DROP CONSTRAINT IF EXISTS auth_group_permissions_pkey;
ALTER TABLE IF EXISTS ONLY public.auth_group_permissions DROP CONSTRAINT IF EXISTS auth_group_permissions_group_id_permission_id_0cd325b0_uniq;
ALTER TABLE IF EXISTS ONLY public.auth_group DROP CONSTRAINT IF EXISTS auth_group_name_key;
ALTER TABLE IF EXISTS ONLY public.analytics_analyticsevent DROP CONSTRAINT IF EXISTS analytics_analyticsevent_pkey;
DROP TABLE IF EXISTS public.orders_bouquetrequest;
DROP TABLE IF EXISTS public.django_session;
DROP TABLE IF EXISTS public.django_migrations;
DROP TABLE IF EXISTS public.django_content_type;
DROP TABLE IF EXISTS public.django_admin_log;
DROP TABLE IF EXISTS public.content_promoblock;
DROP TABLE IF EXISTS public.content_pagecontent;
DROP TABLE IF EXISTS public.content_advantage;
DROP TABLE IF EXISTS public.catalog_storelocation;
DROP TABLE IF EXISTS public.catalog_product_filter_options;
DROP TABLE IF EXISTS public.catalog_product_categories;
DROP TABLE IF EXISTS public.catalog_product;
DROP TABLE IF EXISTS public.catalog_inventoryitem;
DROP TABLE IF EXISTS public.catalog_filteroption;
DROP TABLE IF EXISTS public.catalog_filtergroup;
DROP TABLE IF EXISTS public.catalog_category;
DROP TABLE IF EXISTS public.auth_user_user_permissions;
DROP TABLE IF EXISTS public.auth_user_groups;
DROP TABLE IF EXISTS public.auth_user;
DROP TABLE IF EXISTS public.auth_permission;
DROP TABLE IF EXISTS public.auth_group_permissions;
DROP TABLE IF EXISTS public.auth_group;
DROP TABLE IF EXISTS public.analytics_analyticsevent;
SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: analytics_analyticsevent; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.analytics_analyticsevent (
    id bigint NOT NULL,
    event_type character varying(30) NOT NULL,
    ip_address inet,
    user_agent character varying(500) NOT NULL,
    created_at timestamp with time zone NOT NULL,
    product_id bigint,
    user_id integer
);


--
-- Name: analytics_analyticsevent_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.analytics_analyticsevent ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.analytics_analyticsevent_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_group; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_group (
    id integer NOT NULL,
    name character varying(150) NOT NULL
);


--
-- Name: auth_group_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_group ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_group_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_group_permissions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_group_permissions (
    id bigint NOT NULL,
    group_id integer NOT NULL,
    permission_id integer NOT NULL
);


--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_group_permissions ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_group_permissions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_permission; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_permission (
    id integer NOT NULL,
    name character varying(255) NOT NULL,
    content_type_id integer NOT NULL,
    codename character varying(100) NOT NULL
);


--
-- Name: auth_permission_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_permission ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_permission_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_user (
    id integer NOT NULL,
    password character varying(128) NOT NULL,
    last_login timestamp with time zone,
    is_superuser boolean NOT NULL,
    username character varying(150) NOT NULL,
    first_name character varying(150) NOT NULL,
    last_name character varying(150) NOT NULL,
    email character varying(254) NOT NULL,
    is_staff boolean NOT NULL,
    is_active boolean NOT NULL,
    date_joined timestamp with time zone NOT NULL
);


--
-- Name: auth_user_groups; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_user_groups (
    id bigint NOT NULL,
    user_id integer NOT NULL,
    group_id integer NOT NULL
);


--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_user_groups ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_groups_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_user ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: auth_user_user_permissions; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.auth_user_user_permissions (
    id bigint NOT NULL,
    user_id integer NOT NULL,
    permission_id integer NOT NULL
);


--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.auth_user_user_permissions ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.auth_user_user_permissions_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_category; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_category (
    id bigint NOT NULL,
    name character varying(120) NOT NULL,
    slug character varying(140) NOT NULL,
    is_active boolean NOT NULL
);


--
-- Name: catalog_category_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_category ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_category_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_filtergroup; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_filtergroup (
    id bigint NOT NULL,
    name character varying(120) NOT NULL,
    slug character varying(140) NOT NULL,
    is_active boolean NOT NULL,
    sort_order integer NOT NULL,
    CONSTRAINT catalog_filtergroup_sort_order_check CHECK ((sort_order >= 0))
);


--
-- Name: catalog_filtergroup_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_filtergroup ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_filtergroup_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_filteroption; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_filteroption (
    id bigint NOT NULL,
    name character varying(120) NOT NULL,
    slug character varying(160) NOT NULL,
    is_active boolean NOT NULL,
    sort_order integer NOT NULL,
    group_id bigint NOT NULL,
    CONSTRAINT catalog_filteroption_sort_order_check CHECK ((sort_order >= 0))
);


--
-- Name: catalog_filteroption_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_filteroption ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_filteroption_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_inventoryitem; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_inventoryitem (
    id bigint NOT NULL,
    quantity integer NOT NULL,
    low_stock_threshold integer NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    product_id bigint NOT NULL,
    store_id bigint NOT NULL,
    CONSTRAINT catalog_inventoryitem_low_stock_threshold_check CHECK ((low_stock_threshold >= 0)),
    CONSTRAINT catalog_inventoryitem_quantity_check CHECK ((quantity >= 0))
);


--
-- Name: catalog_inventoryitem_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_inventoryitem ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_inventoryitem_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_product; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_product (
    id bigint NOT NULL,
    name character varying(180) NOT NULL,
    slug character varying(200) NOT NULL,
    product_type character varying(20) NOT NULL,
    description text NOT NULL,
    price numeric(10,2) NOT NULL,
    image character varying(100),
    is_active boolean NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    category_id bigint,
    bestseller boolean NOT NULL,
    is_new boolean NOT NULL
);


--
-- Name: catalog_product_categories; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_product_categories (
    id bigint NOT NULL,
    product_id bigint NOT NULL,
    category_id bigint NOT NULL
);


--
-- Name: catalog_product_categories_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_product_categories ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_product_categories_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_product_filter_options; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_product_filter_options (
    id bigint NOT NULL,
    product_id bigint NOT NULL,
    filteroption_id bigint NOT NULL
);


--
-- Name: catalog_product_filter_options_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_product_filter_options ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_product_filter_options_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_product_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_product ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_product_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: catalog_storelocation; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.catalog_storelocation (
    id bigint NOT NULL,
    name character varying(160) NOT NULL,
    address character varying(255) NOT NULL,
    phone character varying(40) NOT NULL,
    is_active boolean NOT NULL
);


--
-- Name: catalog_storelocation_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.catalog_storelocation ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.catalog_storelocation_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: content_advantage; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.content_advantage (
    id bigint NOT NULL,
    title character varying(160) NOT NULL,
    text text NOT NULL,
    image character varying(100),
    external_image_url character varying(200) NOT NULL,
    is_active boolean NOT NULL,
    sort_order integer NOT NULL,
    CONSTRAINT content_advantage_sort_order_check CHECK ((sort_order >= 0))
);


--
-- Name: content_advantage_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.content_advantage ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.content_advantage_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: content_pagecontent; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.content_pagecontent (
    id bigint NOT NULL,
    slug character varying(40) NOT NULL,
    title character varying(220) NOT NULL,
    subtitle character varying(255) NOT NULL,
    body text NOT NULL,
    image character varying(100),
    is_active boolean NOT NULL,
    updated_at timestamp with time zone NOT NULL
);


--
-- Name: content_pagecontent_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.content_pagecontent ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.content_pagecontent_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: content_promoblock; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.content_promoblock (
    id bigint NOT NULL,
    placement character varying(30) NOT NULL,
    title character varying(220) NOT NULL,
    subtitle text NOT NULL,
    button_text character varying(80) NOT NULL,
    button_url character varying(180) NOT NULL,
    image character varying(100),
    external_image_url character varying(200) NOT NULL,
    is_active boolean NOT NULL,
    sort_order integer NOT NULL,
    CONSTRAINT content_promoblock_sort_order_check CHECK ((sort_order >= 0))
);


--
-- Name: content_promoblock_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.content_promoblock ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.content_promoblock_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_admin_log; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.django_admin_log (
    id integer NOT NULL,
    action_time timestamp with time zone NOT NULL,
    object_id text,
    object_repr character varying(200) NOT NULL,
    action_flag smallint NOT NULL,
    change_message text NOT NULL,
    content_type_id integer,
    user_id integer NOT NULL,
    CONSTRAINT django_admin_log_action_flag_check CHECK ((action_flag >= 0))
);


--
-- Name: django_admin_log_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.django_admin_log ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_admin_log_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_content_type; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.django_content_type (
    id integer NOT NULL,
    app_label character varying(100) NOT NULL,
    model character varying(100) NOT NULL
);


--
-- Name: django_content_type_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.django_content_type ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_content_type_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_migrations; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.django_migrations (
    id bigint NOT NULL,
    app character varying(255) NOT NULL,
    name character varying(255) NOT NULL,
    applied timestamp with time zone NOT NULL
);


--
-- Name: django_migrations_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.django_migrations ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.django_migrations_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Name: django_session; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.django_session (
    session_key character varying(40) NOT NULL,
    session_data text NOT NULL,
    expire_date timestamp with time zone NOT NULL
);


--
-- Name: orders_bouquetrequest; Type: TABLE; Schema: public; Owner: -
--

CREATE TABLE public.orders_bouquetrequest (
    id bigint NOT NULL,
    customer_name character varying(160) NOT NULL,
    phone character varying(40) NOT NULL,
    comment text NOT NULL,
    budget numeric(10,2),
    preferred_pickup_at timestamp with time zone,
    photo character varying(100),
    status character varying(20) NOT NULL,
    admin_note text NOT NULL,
    created_at timestamp with time zone NOT NULL,
    updated_at timestamp with time zone NOT NULL,
    user_id integer,
    product_id bigint,
    quantity integer NOT NULL,
    CONSTRAINT orders_bouquetrequest_quantity_check CHECK ((quantity >= 0))
);


--
-- Name: orders_bouquetrequest_id_seq; Type: SEQUENCE; Schema: public; Owner: -
--

ALTER TABLE public.orders_bouquetrequest ALTER COLUMN id ADD GENERATED BY DEFAULT AS IDENTITY (
    SEQUENCE NAME public.orders_bouquetrequest_id_seq
    START WITH 1
    INCREMENT BY 1
    NO MINVALUE
    NO MAXVALUE
    CACHE 1
);


--
-- Data for Name: analytics_analyticsevent; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.analytics_analyticsevent (id, event_type, ip_address, user_agent, created_at, product_id, user_id) FROM stdin;
1	product_view	172.18.0.4	node	2026-06-30 13:32:13.971945+00	2	\N
2	product_view	172.18.0.4	node	2026-06-30 13:33:13.9046+00	4	\N
3	product_view	172.18.0.4	node	2026-06-30 13:35:07.472744+00	4	\N
4	site_visit	172.18.0.1	Mozilla/5.0 (Windows NT 10.0; Microsoft Windows 10.0.26200; ru-RU) PowerShell/7.6.3	2026-06-30 13:40:41.511586+00	\N	\N
\.


--
-- Data for Name: auth_group; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_group (id, name) FROM stdin;
\.


--
-- Data for Name: auth_group_permissions; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_group_permissions (id, group_id, permission_id) FROM stdin;
\.


--
-- Data for Name: auth_permission; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_permission (id, name, content_type_id, codename) FROM stdin;
1	Can add log entry	1	add_logentry
2	Can change log entry	1	change_logentry
3	Can delete log entry	1	delete_logentry
4	Can view log entry	1	view_logentry
5	Can add permission	2	add_permission
6	Can change permission	2	change_permission
7	Can delete permission	2	delete_permission
8	Can view permission	2	view_permission
9	Can add group	3	add_group
10	Can change group	3	change_group
11	Can delete group	3	delete_group
12	Can view group	3	view_group
13	Can add user	4	add_user
14	Can change user	4	change_user
15	Can delete user	4	delete_user
16	Can view user	4	view_user
17	Can add content type	5	add_contenttype
18	Can change content type	5	change_contenttype
19	Can delete content type	5	delete_contenttype
20	Can view content type	5	view_contenttype
21	Can add session	6	add_session
22	Can change session	6	change_session
23	Can delete session	6	delete_session
24	Can view session	6	view_session
25	Can add Категория	7	add_category
26	Can change Категория	7	change_category
27	Can delete Категория	7	delete_category
28	Can view Категория	7	view_category
29	Can add Точка продаж	8	add_storelocation
30	Can change Точка продаж	8	change_storelocation
31	Can delete Точка продаж	8	delete_storelocation
32	Can view Точка продаж	8	view_storelocation
33	Can add Товар	9	add_product
34	Can change Товар	9	change_product
35	Can delete Товар	9	delete_product
36	Can view Товар	9	view_product
37	Can add Остаток	10	add_inventoryitem
38	Can change Остаток	10	change_inventoryitem
39	Can delete Остаток	10	delete_inventoryitem
40	Can view Остаток	10	view_inventoryitem
41	Can add Заявка на букет	11	add_bouquetrequest
42	Can change Заявка на букет	11	change_bouquetrequest
43	Can delete Заявка на букет	11	delete_bouquetrequest
44	Can view Заявка на букет	11	view_bouquetrequest
45	Can add Событие аналитики	12	add_analyticsevent
46	Can change Событие аналитики	12	change_analyticsevent
47	Can delete Событие аналитики	12	delete_analyticsevent
48	Can view Событие аналитики	12	view_analyticsevent
49	Can add Группа фильтров	13	add_filtergroup
50	Can change Группа фильтров	13	change_filtergroup
51	Can delete Группа фильтров	13	delete_filtergroup
52	Can view Группа фильтров	13	view_filtergroup
53	Can add Значение фильтра	14	add_filteroption
54	Can change Значение фильтра	14	change_filteroption
55	Can delete Значение фильтра	14	delete_filteroption
56	Can view Значение фильтра	14	view_filteroption
57	Can add Преимущество	15	add_advantage
58	Can change Преимущество	15	change_advantage
59	Can delete Преимущество	15	delete_advantage
60	Can view Преимущество	15	view_advantage
61	Can add Контент страницы	16	add_pagecontent
62	Can change Контент страницы	16	change_pagecontent
63	Can delete Контент страницы	16	delete_pagecontent
64	Can view Контент страницы	16	view_pagecontent
65	Can add Промо-блок	17	add_promoblock
66	Can change Промо-блок	17	change_promoblock
67	Can delete Промо-блок	17	delete_promoblock
68	Can view Промо-блок	17	view_promoblock
\.


--
-- Data for Name: auth_user; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_user (id, password, last_login, is_superuser, username, first_name, last_name, email, is_staff, is_active, date_joined) FROM stdin;
2	pbkdf2_sha256$720000$9VM25jW2bJ1byVmTEHWowW$PAsHn7FHiM4rHU+JFA/wwADO05Uwc93P7x7CaApmH+E=	\N	f	+70000000001	Test	User		f	t	2026-06-30 09:52:54.090581+00
1	pbkdf2_sha256$720000$uWuekYEN3z20O9bWGcXF9l$Hs+lcguzxpTklDPAwJdtM/zHBQoeuh/l3hl6JUWK4p4=	2026-06-30 09:45:33+00	t	+70000000000			admin@admin.ru	t	t	2026-06-30 09:45:13+00
\.


--
-- Data for Name: auth_user_groups; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_user_groups (id, user_id, group_id) FROM stdin;
\.


--
-- Data for Name: auth_user_user_permissions; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.auth_user_user_permissions (id, user_id, permission_id) FROM stdin;
\.


--
-- Data for Name: catalog_category; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_category (id, name, slug, is_active) FROM stdin;
1	Розы	roses	t
2	розовый	розовый	t
3	белый	белый	t
4	бордовый	бордовый	t
5	желтый	желтый	t
6	зеленый	зеленый	t
7	красный	красный	t
8	пудровый	пудровый	t
9	романтичный	романтичный	t
10	спокойный	спокойный	t
11	праздничный	праздничный	t
12	глубокий	глубокий	t
13	легкий	легкий	t
14	минималистичный	минималистичный	t
15	смелый	смелый	t
16	воздушный	воздушный	t
17	свидание	свидание	t
18	день рождения	день-рождения	t
19	юбилей	юбилей	t
20	вечер	вечер	t
21	без повода	без-повода	t
22	дом	дом	t
23	поздравление	поздравление	t
24	свадьба	свадьба	t
25	S	s	t
26	M	m	t
27	L	l	t
\.


--
-- Data for Name: catalog_filtergroup; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_filtergroup (id, name, slug, is_active, sort_order) FROM stdin;
1	Цвет	color	t	10
2	Настроение	mood	t	20
3	Повод	occasion	t	30
4	Размер	size	t	40
\.


--
-- Data for Name: catalog_filteroption; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_filteroption (id, name, slug, is_active, sort_order, group_id) FROM stdin;
1	розовый	розовый	t	10	1
2	белый	белый	t	20	1
3	бордовый	бордовый	t	30	1
4	желтый	желтый	t	40	1
5	зеленый	зеленый	t	50	1
6	красный	красный	t	60	1
7	пудровый	пудровый	t	70	1
8	романтичный	романтичный	t	10	2
9	спокойный	спокойный	t	20	2
10	праздничный	праздничный	t	30	2
11	глубокий	глубокий	t	40	2
12	легкий	легкий	t	50	2
13	минималистичный	минималистичный	t	60	2
14	смелый	смелый	t	70	2
15	воздушный	воздушный	t	80	2
16	свидание	свидание	t	10	3
17	день рождения	день рождения	t	20	3
18	юбилей	юбилей	t	30	3
19	вечер	вечер	t	40	3
20	без повода	без повода	t	50	3
21	дом	дом	t	60	3
22	поздравление	поздравление	t	70	3
23	свадьба	свадьба	t	80	3
24	S	S	t	10	4
25	M	M	t	20	4
26	L	L	t	30	4
\.


--
-- Data for Name: catalog_inventoryitem; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_inventoryitem (id, quantity, low_stock_threshold, updated_at, product_id, store_id) FROM stdin;
1	150	5	2026-06-30 10:19:27.425496+00	1	1
\.


--
-- Data for Name: catalog_product; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_product (id, name, slug, product_type, description, price, image, is_active, created_at, updated_at, category_id, bestseller, is_new) FROM stdin;
1	Роза красная	роза-красная	flower	Розы голландские	140.00	products/roza-60sm-490x653.webp	t	2026-06-30 10:19:08.653148+00	2026-06-30 10:19:08.653163+00	1	f	f
2	букет1	buket1	bouquet	123123123123	5000.00	products/55wzifly6xyyla5ig4c41516yoa8w9ki.png	t	2026-06-30 12:31:26.38706+00	2026-06-30 12:31:26.387075+00	1	t	t
3	Роза2	roses2	flower	йцуйцуйцу	150.00	products/roza-60sm-490x653_cLfJplo.webp	t	2026-06-30 12:43:16.784747+00	2026-06-30 12:43:16.78476+00	20	t	t
4	Тюльпан	qweqweqwe	flower	123123123	110.00	products/images.jpg	t	2026-06-30 12:54:57.294674+00	2026-06-30 12:54:57.294717+00	11	t	t
\.


--
-- Data for Name: catalog_product_categories; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_product_categories (id, product_id, category_id) FROM stdin;
1	1	1
3	2	7
4	2	9
5	2	18
6	2	19
7	2	21
8	2	23
9	3	1
10	3	9
11	4	5
12	4	6
13	4	7
\.


--
-- Data for Name: catalog_product_filter_options; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_product_filter_options (id, product_id, filteroption_id) FROM stdin;
\.


--
-- Data for Name: catalog_storelocation; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.catalog_storelocation (id, name, address, phone, is_active) FROM stdin;
1	Точка 1	Укажите адрес первой точки		t
2	Точка 2	Укажите адрес второй точки		t
\.


--
-- Data for Name: content_advantage; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.content_advantage (id, title, text, image, external_image_url, is_active, sort_order) FROM stdin;
1	Собираем не по шаблону	Каждый букет адаптируем под повод, оттенки, настроение и бюджет.		https://images.unsplash.com/photo-1531120364508-a6b656c3e78f?auto=format&fit=crop&w=900&q=80	t	10
2	Фото перед отправкой	Покажем результат до доставки, чтобы вы видели композицию заранее.		https://images.unsplash.com/photo-1533616688419-b7a585564566?auto=format&fit=crop&w=900&q=80	t	20
3	Свежие поставки	Работаем с остатками по точкам и быстро обновляем витрину.		https://images.unsplash.com/photo-1567696153798-9111f9cd3d0d?auto=format&fit=crop&w=900&q=80	t	30
\.


--
-- Data for Name: content_pagecontent; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.content_pagecontent (id, slug, title, subtitle, body, image, is_active, updated_at) FROM stdin;
1	home	НЕ БУКЕТ	Цветы без шаблонов	Собираем цветы как личное сообщение: точно, красиво, без случайных решений.		t	2026-06-30 12:08:28.035683+00
3	delivery	Привезем красиво и вовремя	Доставка	Доставка работает ежедневно. Для индивидуальных букетов лучше оставить заявку заранее.		t	2026-06-30 12:08:28.039385+00
4	about	НЕ БУКЕТ - это цветы с интонацией	О нас	Мы делаем композиции, которые не выглядят случайными.		t	2026-06-30 12:08:28.041042+00
2	catalog	Выберите свой НЕ&nbsp;БУКЕТ	Каталог	Фильтруйте по типу, категории, настроению, поводу, цене и другим параметрам.		t	2026-06-30 12:40:02.452378+00
\.


--
-- Data for Name: content_promoblock; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.content_promoblock (id, placement, title, subtitle, button_text, button_url, image, external_image_url, is_active, sort_order) FROM stdin;
1	hero	НЕ БУКЕТ	Собираем цветы как личное сообщение: точно, красиво, без шаблонов.	В каталог	/catalog		https://images.unsplash.com/photo-1468327768560-75b778cbb551?auto=format&fit=crop&w=1800&q=80	t	10
2	hero	Цветы с характером	Готовые букеты, редкие сочетания и композиции по фото для важных моментов.	Смотреть каталог	/catalog		https://images.unsplash.com/photo-1487070183336-b863922373d4?auto=format&fit=crop&w=1800&q=80	t	20
3	hero	Две точки. Один стиль.	Проверяйте наличие, выбирайте точку и заказывайте свежие композиции каждый день.	Выбрать букет	/catalog		https://images.unsplash.com/photo-1561181286-d3fee7d55364?auto=format&fit=crop&w=1800&q=80	t	30
4	full_width	Каждая композиция звучит по-своему	Мы любим смелые формы, глубокие оттенки и букеты для конкретного человека.				https://images.unsplash.com/photo-1455659817273-f96807779a8a?auto=format&fit=crop&w=1800&q=80	t	10
\.


--
-- Data for Name: django_admin_log; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.django_admin_log (id, action_time, object_id, object_repr, action_flag, change_message, content_type_id, user_id) FROM stdin;
1	2026-06-30 10:15:55.122353+00	1	+70000000000	2	[{"changed": {"fields": ["Username"]}}]	4	1
2	2026-06-30 12:40:02.453875+00	2	Каталог	2	[{"changed": {"fields": ["\\u0417\\u0430\\u0433\\u043e\\u043b\\u043e\\u0432\\u043e\\u043a"]}}]	16	1
\.


--
-- Data for Name: django_content_type; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.django_content_type (id, app_label, model) FROM stdin;
1	admin	logentry
2	auth	permission
3	auth	group
4	auth	user
5	contenttypes	contenttype
6	sessions	session
7	catalog	category
8	catalog	storelocation
9	catalog	product
10	catalog	inventoryitem
11	orders	bouquetrequest
12	analytics	analyticsevent
13	catalog	filtergroup
14	catalog	filteroption
15	content	advantage
16	content	pagecontent
17	content	promoblock
\.


--
-- Data for Name: django_migrations; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.django_migrations (id, app, name, applied) FROM stdin;
1	contenttypes	0001_initial	2026-06-30 09:43:53.865239+00
2	auth	0001_initial	2026-06-30 09:43:53.949545+00
3	admin	0001_initial	2026-06-30 09:43:53.973812+00
4	admin	0002_logentry_remove_auto_add	2026-06-30 09:43:53.98044+00
5	admin	0003_logentry_add_action_flag_choices	2026-06-30 09:43:53.986576+00
6	catalog	0001_initial	2026-06-30 09:43:54.066286+00
7	analytics	0001_initial	2026-06-30 09:43:54.097647+00
8	contenttypes	0002_remove_content_type_name	2026-06-30 09:43:54.114711+00
9	auth	0002_alter_permission_name_max_length	2026-06-30 09:43:54.12521+00
10	auth	0003_alter_user_email_max_length	2026-06-30 09:43:54.13239+00
11	auth	0004_alter_user_username_opts	2026-06-30 09:43:54.13861+00
12	auth	0005_alter_user_last_login_null	2026-06-30 09:43:54.146296+00
13	auth	0006_require_contenttypes_0002	2026-06-30 09:43:54.148353+00
14	auth	0007_alter_validators_add_error_messages	2026-06-30 09:43:54.154611+00
15	auth	0008_alter_user_username_max_length	2026-06-30 09:43:54.167965+00
16	auth	0009_alter_user_last_name_max_length	2026-06-30 09:43:54.175162+00
17	auth	0010_alter_group_name_max_length	2026-06-30 09:43:54.185815+00
18	auth	0011_update_proxy_permissions	2026-06-30 09:43:54.194253+00
19	auth	0012_alter_user_first_name_max_length	2026-06-30 09:43:54.201791+00
20	catalog	0002_seed_store_locations	2026-06-30 09:43:54.214479+00
21	orders	0001_initial	2026-06-30 09:43:54.237636+00
22	sessions	0001_initial	2026-06-30 09:43:54.254651+00
23	catalog	0003_filters_product_content_fields	2026-06-30 12:08:27.988697+00
24	content	0001_initial	2026-06-30 12:08:28.059307+00
25	catalog	0004_move_filter_options_to_categories	2026-06-30 12:25:58.120194+00
26	orders	0002_bouquetrequest_product_bouquetrequest_quantity	2026-06-30 13:30:44.009613+00
\.


--
-- Data for Name: django_session; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.django_session (session_key, session_data, expire_date) FROM stdin;
j7mm8xv3f63xk6kbvcqhfy4wcl3p1c72	.eJxVjDsOwjAQBe_iGlm2E_8o6TmDtV7v4gBypDipEHeHSCmgfTPzXiLBtta0dVrSVMRZaHH63TLgg9oOyh3abZY4t3WZstwVedAur3Oh5-Vw_w4q9PqteXRRe3JkOXjPHhACEsVC1iocmMA4Y0llYAVRjzB4lzmQQ45GcRbvDwdWOQg:1weV25:_qBcc-Toh_7hX2onQLO0fH1sFWxiuEn3j_GhUD1wsuM	2026-07-14 09:45:33.457071+00
\.


--
-- Data for Name: orders_bouquetrequest; Type: TABLE DATA; Schema: public; Owner: -
--

COPY public.orders_bouquetrequest (id, customer_name, phone, comment, budget, preferred_pickup_at, photo, status, admin_note, created_at, updated_at, user_id, product_id, quantity) FROM stdin;
2	ТЕСТ	+71111111111	йцуйцуйцуйцу	11111.00	2026-07-13 07:00:00+00	bouquet_requests/55wzifly6xyyla5ig4c41516yoa8w9ki.png	new		2026-06-30 13:12:17.924376+00	2026-06-30 13:12:17.924387+00	\N	\N	1
4	ТЕСТ	+71231234545	Товар: Тюльпан\r\nКоличество: 20\r\nКомментарий: Сначала позвонить	2200.00	2026-07-13 07:00:00+00		new		2026-06-30 13:33:54.082802+00	2026-06-30 13:33:54.082808+00	\N	4	20
\.


--
-- Name: analytics_analyticsevent_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.analytics_analyticsevent_id_seq', 4, true);


--
-- Name: auth_group_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_group_id_seq', 1, false);


--
-- Name: auth_group_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_group_permissions_id_seq', 1, false);


--
-- Name: auth_permission_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_permission_id_seq', 68, true);


--
-- Name: auth_user_groups_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_user_groups_id_seq', 1, false);


--
-- Name: auth_user_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_user_id_seq', 2, true);


--
-- Name: auth_user_user_permissions_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.auth_user_user_permissions_id_seq', 1, false);


--
-- Name: catalog_category_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_category_id_seq', 27, true);


--
-- Name: catalog_filtergroup_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_filtergroup_id_seq', 4, true);


--
-- Name: catalog_filteroption_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_filteroption_id_seq', 26, true);


--
-- Name: catalog_inventoryitem_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_inventoryitem_id_seq', 1, true);


--
-- Name: catalog_product_categories_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_product_categories_id_seq', 13, true);


--
-- Name: catalog_product_filter_options_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_product_filter_options_id_seq', 1, false);


--
-- Name: catalog_product_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_product_id_seq', 4, true);


--
-- Name: catalog_storelocation_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.catalog_storelocation_id_seq', 2, true);


--
-- Name: content_advantage_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.content_advantage_id_seq', 3, true);


--
-- Name: content_pagecontent_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.content_pagecontent_id_seq', 4, true);


--
-- Name: content_promoblock_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.content_promoblock_id_seq', 4, true);


--
-- Name: django_admin_log_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.django_admin_log_id_seq', 2, true);


--
-- Name: django_content_type_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.django_content_type_id_seq', 17, true);


--
-- Name: django_migrations_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.django_migrations_id_seq', 26, true);


--
-- Name: orders_bouquetrequest_id_seq; Type: SEQUENCE SET; Schema: public; Owner: -
--

SELECT pg_catalog.setval('public.orders_bouquetrequest_id_seq', 4, true);


--
-- Name: analytics_analyticsevent analytics_analyticsevent_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.analytics_analyticsevent
    ADD CONSTRAINT analytics_analyticsevent_pkey PRIMARY KEY (id);


--
-- Name: auth_group auth_group_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group
    ADD CONSTRAINT auth_group_name_key UNIQUE (name);


--
-- Name: auth_group_permissions auth_group_permissions_group_id_permission_id_0cd325b0_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_group_id_permission_id_0cd325b0_uniq UNIQUE (group_id, permission_id);


--
-- Name: auth_group_permissions auth_group_permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_pkey PRIMARY KEY (id);


--
-- Name: auth_group auth_group_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group
    ADD CONSTRAINT auth_group_pkey PRIMARY KEY (id);


--
-- Name: auth_permission auth_permission_content_type_id_codename_01ab375a_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_content_type_id_codename_01ab375a_uniq UNIQUE (content_type_id, codename);


--
-- Name: auth_permission auth_permission_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_pkey PRIMARY KEY (id);


--
-- Name: auth_user_groups auth_user_groups_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_pkey PRIMARY KEY (id);


--
-- Name: auth_user_groups auth_user_groups_user_id_group_id_94350c0c_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_user_id_group_id_94350c0c_uniq UNIQUE (user_id, group_id);


--
-- Name: auth_user auth_user_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_pkey PRIMARY KEY (id);


--
-- Name: auth_user_user_permissions auth_user_user_permissions_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_pkey PRIMARY KEY (id);


--
-- Name: auth_user_user_permissions auth_user_user_permissions_user_id_permission_id_14a6b632_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_user_id_permission_id_14a6b632_uniq UNIQUE (user_id, permission_id);


--
-- Name: auth_user auth_user_username_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user
    ADD CONSTRAINT auth_user_username_key UNIQUE (username);


--
-- Name: catalog_category catalog_category_name_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_category
    ADD CONSTRAINT catalog_category_name_key UNIQUE (name);


--
-- Name: catalog_category catalog_category_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_category
    ADD CONSTRAINT catalog_category_pkey PRIMARY KEY (id);


--
-- Name: catalog_category catalog_category_slug_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_category
    ADD CONSTRAINT catalog_category_slug_key UNIQUE (slug);


--
-- Name: catalog_filtergroup catalog_filtergroup_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_filtergroup
    ADD CONSTRAINT catalog_filtergroup_pkey PRIMARY KEY (id);


--
-- Name: catalog_filtergroup catalog_filtergroup_slug_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_filtergroup
    ADD CONSTRAINT catalog_filtergroup_slug_key UNIQUE (slug);


--
-- Name: catalog_filteroption catalog_filteroption_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_filteroption
    ADD CONSTRAINT catalog_filteroption_pkey PRIMARY KEY (id);


--
-- Name: catalog_inventoryitem catalog_inventoryitem_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_inventoryitem
    ADD CONSTRAINT catalog_inventoryitem_pkey PRIMARY KEY (id);


--
-- Name: catalog_product_categories catalog_product_categories_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_categories
    ADD CONSTRAINT catalog_product_categories_pkey PRIMARY KEY (id);


--
-- Name: catalog_product_categories catalog_product_categories_product_id_category_id_9802d7aa_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_categories
    ADD CONSTRAINT catalog_product_categories_product_id_category_id_9802d7aa_uniq UNIQUE (product_id, category_id);


--
-- Name: catalog_product_filter_options catalog_product_filter_o_product_id_filteroption__02bfe2e4_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_filter_options
    ADD CONSTRAINT catalog_product_filter_o_product_id_filteroption__02bfe2e4_uniq UNIQUE (product_id, filteroption_id);


--
-- Name: catalog_product_filter_options catalog_product_filter_options_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_filter_options
    ADD CONSTRAINT catalog_product_filter_options_pkey PRIMARY KEY (id);


--
-- Name: catalog_product catalog_product_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product
    ADD CONSTRAINT catalog_product_pkey PRIMARY KEY (id);


--
-- Name: catalog_product catalog_product_slug_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product
    ADD CONSTRAINT catalog_product_slug_key UNIQUE (slug);


--
-- Name: catalog_storelocation catalog_storelocation_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_storelocation
    ADD CONSTRAINT catalog_storelocation_pkey PRIMARY KEY (id);


--
-- Name: content_advantage content_advantage_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.content_advantage
    ADD CONSTRAINT content_advantage_pkey PRIMARY KEY (id);


--
-- Name: content_pagecontent content_pagecontent_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.content_pagecontent
    ADD CONSTRAINT content_pagecontent_pkey PRIMARY KEY (id);


--
-- Name: content_pagecontent content_pagecontent_slug_key; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.content_pagecontent
    ADD CONSTRAINT content_pagecontent_slug_key UNIQUE (slug);


--
-- Name: content_promoblock content_promoblock_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.content_promoblock
    ADD CONSTRAINT content_promoblock_pkey PRIMARY KEY (id);


--
-- Name: django_admin_log django_admin_log_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_pkey PRIMARY KEY (id);


--
-- Name: django_content_type django_content_type_app_label_model_76bd3d3b_uniq; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_content_type
    ADD CONSTRAINT django_content_type_app_label_model_76bd3d3b_uniq UNIQUE (app_label, model);


--
-- Name: django_content_type django_content_type_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_content_type
    ADD CONSTRAINT django_content_type_pkey PRIMARY KEY (id);


--
-- Name: django_migrations django_migrations_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_migrations
    ADD CONSTRAINT django_migrations_pkey PRIMARY KEY (id);


--
-- Name: django_session django_session_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_session
    ADD CONSTRAINT django_session_pkey PRIMARY KEY (session_key);


--
-- Name: orders_bouquetrequest orders_bouquetrequest_pkey; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.orders_bouquetrequest
    ADD CONSTRAINT orders_bouquetrequest_pkey PRIMARY KEY (id);


--
-- Name: catalog_filteroption unique_filter_option_group_slug; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_filteroption
    ADD CONSTRAINT unique_filter_option_group_slug UNIQUE (group_id, slug);


--
-- Name: catalog_inventoryitem unique_product_store; Type: CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_inventoryitem
    ADD CONSTRAINT unique_product_store UNIQUE (product_id, store_id);


--
-- Name: analytics_analyticsevent_product_id_cdb32e8a; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX analytics_analyticsevent_product_id_cdb32e8a ON public.analytics_analyticsevent USING btree (product_id);


--
-- Name: analytics_analyticsevent_user_id_8dae0d56; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX analytics_analyticsevent_user_id_8dae0d56 ON public.analytics_analyticsevent USING btree (user_id);


--
-- Name: auth_group_name_a6ea08ec_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_group_name_a6ea08ec_like ON public.auth_group USING btree (name varchar_pattern_ops);


--
-- Name: auth_group_permissions_group_id_b120cbf9; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_group_permissions_group_id_b120cbf9 ON public.auth_group_permissions USING btree (group_id);


--
-- Name: auth_group_permissions_permission_id_84c5c92e; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_group_permissions_permission_id_84c5c92e ON public.auth_group_permissions USING btree (permission_id);


--
-- Name: auth_permission_content_type_id_2f476e4b; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_permission_content_type_id_2f476e4b ON public.auth_permission USING btree (content_type_id);


--
-- Name: auth_user_groups_group_id_97559544; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_user_groups_group_id_97559544 ON public.auth_user_groups USING btree (group_id);


--
-- Name: auth_user_groups_user_id_6a12ed8b; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_user_groups_user_id_6a12ed8b ON public.auth_user_groups USING btree (user_id);


--
-- Name: auth_user_user_permissions_permission_id_1fbb5f2c; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_user_user_permissions_permission_id_1fbb5f2c ON public.auth_user_user_permissions USING btree (permission_id);


--
-- Name: auth_user_user_permissions_user_id_a95ead1b; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_user_user_permissions_user_id_a95ead1b ON public.auth_user_user_permissions USING btree (user_id);


--
-- Name: auth_user_username_6821ab7c_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX auth_user_username_6821ab7c_like ON public.auth_user USING btree (username varchar_pattern_ops);


--
-- Name: catalog_category_name_fdc3466c_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_category_name_fdc3466c_like ON public.catalog_category USING btree (name varchar_pattern_ops);


--
-- Name: catalog_category_slug_dbf63ad0_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_category_slug_dbf63ad0_like ON public.catalog_category USING btree (slug varchar_pattern_ops);


--
-- Name: catalog_filtergroup_slug_92a0a9fa_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_filtergroup_slug_92a0a9fa_like ON public.catalog_filtergroup USING btree (slug varchar_pattern_ops);


--
-- Name: catalog_filteroption_group_id_c01b71df; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_filteroption_group_id_c01b71df ON public.catalog_filteroption USING btree (group_id);


--
-- Name: catalog_filteroption_slug_3ee29b65; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_filteroption_slug_3ee29b65 ON public.catalog_filteroption USING btree (slug);


--
-- Name: catalog_filteroption_slug_3ee29b65_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_filteroption_slug_3ee29b65_like ON public.catalog_filteroption USING btree (slug varchar_pattern_ops);


--
-- Name: catalog_inventoryitem_product_id_9963d573; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_inventoryitem_product_id_9963d573 ON public.catalog_inventoryitem USING btree (product_id);


--
-- Name: catalog_inventoryitem_store_id_1899343e; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_inventoryitem_store_id_1899343e ON public.catalog_inventoryitem USING btree (store_id);


--
-- Name: catalog_product_categories_category_id_f9457ae1; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_categories_category_id_f9457ae1 ON public.catalog_product_categories USING btree (category_id);


--
-- Name: catalog_product_categories_product_id_be67c3f5; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_categories_product_id_be67c3f5 ON public.catalog_product_categories USING btree (product_id);


--
-- Name: catalog_product_category_id_35bf920b; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_category_id_35bf920b ON public.catalog_product USING btree (category_id);


--
-- Name: catalog_product_filter_options_filteroption_id_9fba7120; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_filter_options_filteroption_id_9fba7120 ON public.catalog_product_filter_options USING btree (filteroption_id);


--
-- Name: catalog_product_filter_options_product_id_455ecc76; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_filter_options_product_id_455ecc76 ON public.catalog_product_filter_options USING btree (product_id);


--
-- Name: catalog_product_slug_f37848b0_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX catalog_product_slug_f37848b0_like ON public.catalog_product USING btree (slug varchar_pattern_ops);


--
-- Name: content_pagecontent_slug_204183a1_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX content_pagecontent_slug_204183a1_like ON public.content_pagecontent USING btree (slug varchar_pattern_ops);


--
-- Name: django_admin_log_content_type_id_c4bce8eb; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX django_admin_log_content_type_id_c4bce8eb ON public.django_admin_log USING btree (content_type_id);


--
-- Name: django_admin_log_user_id_c564eba6; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX django_admin_log_user_id_c564eba6 ON public.django_admin_log USING btree (user_id);


--
-- Name: django_session_expire_date_a5c62663; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX django_session_expire_date_a5c62663 ON public.django_session USING btree (expire_date);


--
-- Name: django_session_session_key_c0390e0f_like; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX django_session_session_key_c0390e0f_like ON public.django_session USING btree (session_key varchar_pattern_ops);


--
-- Name: orders_bouquetrequest_product_id_fb108dc5; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX orders_bouquetrequest_product_id_fb108dc5 ON public.orders_bouquetrequest USING btree (product_id);


--
-- Name: orders_bouquetrequest_user_id_63c56637; Type: INDEX; Schema: public; Owner: -
--

CREATE INDEX orders_bouquetrequest_user_id_63c56637 ON public.orders_bouquetrequest USING btree (user_id);


--
-- Name: analytics_analyticsevent analytics_analyticse_product_id_cdb32e8a_fk_catalog_p; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.analytics_analyticsevent
    ADD CONSTRAINT analytics_analyticse_product_id_cdb32e8a_fk_catalog_p FOREIGN KEY (product_id) REFERENCES public.catalog_product(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: analytics_analyticsevent analytics_analyticsevent_user_id_8dae0d56_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.analytics_analyticsevent
    ADD CONSTRAINT analytics_analyticsevent_user_id_8dae0d56_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_group_permissions auth_group_permissio_permission_id_84c5c92e_fk_auth_perm; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissio_permission_id_84c5c92e_fk_auth_perm FOREIGN KEY (permission_id) REFERENCES public.auth_permission(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_group_permissions auth_group_permissions_group_id_b120cbf9_fk_auth_group_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_group_permissions
    ADD CONSTRAINT auth_group_permissions_group_id_b120cbf9_fk_auth_group_id FOREIGN KEY (group_id) REFERENCES public.auth_group(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_permission auth_permission_content_type_id_2f476e4b_fk_django_co; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_permission
    ADD CONSTRAINT auth_permission_content_type_id_2f476e4b_fk_django_co FOREIGN KEY (content_type_id) REFERENCES public.django_content_type(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_groups auth_user_groups_group_id_97559544_fk_auth_group_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_group_id_97559544_fk_auth_group_id FOREIGN KEY (group_id) REFERENCES public.auth_group(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_groups auth_user_groups_user_id_6a12ed8b_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_groups
    ADD CONSTRAINT auth_user_groups_user_id_6a12ed8b_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_user_permissions auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm FOREIGN KEY (permission_id) REFERENCES public.auth_permission(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: auth_user_user_permissions auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.auth_user_user_permissions
    ADD CONSTRAINT auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_filteroption catalog_filteroption_group_id_c01b71df_fk_catalog_f; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_filteroption
    ADD CONSTRAINT catalog_filteroption_group_id_c01b71df_fk_catalog_f FOREIGN KEY (group_id) REFERENCES public.catalog_filtergroup(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_inventoryitem catalog_inventoryite_store_id_1899343e_fk_catalog_s; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_inventoryitem
    ADD CONSTRAINT catalog_inventoryite_store_id_1899343e_fk_catalog_s FOREIGN KEY (store_id) REFERENCES public.catalog_storelocation(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_inventoryitem catalog_inventoryitem_product_id_9963d573_fk_catalog_product_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_inventoryitem
    ADD CONSTRAINT catalog_inventoryitem_product_id_9963d573_fk_catalog_product_id FOREIGN KEY (product_id) REFERENCES public.catalog_product(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_product_categories catalog_product_cate_category_id_f9457ae1_fk_catalog_c; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_categories
    ADD CONSTRAINT catalog_product_cate_category_id_f9457ae1_fk_catalog_c FOREIGN KEY (category_id) REFERENCES public.catalog_category(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_product_categories catalog_product_cate_product_id_be67c3f5_fk_catalog_p; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_categories
    ADD CONSTRAINT catalog_product_cate_product_id_be67c3f5_fk_catalog_p FOREIGN KEY (product_id) REFERENCES public.catalog_product(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_product catalog_product_category_id_35bf920b_fk_catalog_category_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product
    ADD CONSTRAINT catalog_product_category_id_35bf920b_fk_catalog_category_id FOREIGN KEY (category_id) REFERENCES public.catalog_category(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_product_filter_options catalog_product_filt_filteroption_id_9fba7120_fk_catalog_f; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_filter_options
    ADD CONSTRAINT catalog_product_filt_filteroption_id_9fba7120_fk_catalog_f FOREIGN KEY (filteroption_id) REFERENCES public.catalog_filteroption(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: catalog_product_filter_options catalog_product_filt_product_id_455ecc76_fk_catalog_p; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.catalog_product_filter_options
    ADD CONSTRAINT catalog_product_filt_product_id_455ecc76_fk_catalog_p FOREIGN KEY (product_id) REFERENCES public.catalog_product(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: django_admin_log django_admin_log_content_type_id_c4bce8eb_fk_django_co; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_content_type_id_c4bce8eb_fk_django_co FOREIGN KEY (content_type_id) REFERENCES public.django_content_type(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: django_admin_log django_admin_log_user_id_c564eba6_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.django_admin_log
    ADD CONSTRAINT django_admin_log_user_id_c564eba6_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: orders_bouquetrequest orders_bouquetrequest_product_id_fb108dc5_fk_catalog_product_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.orders_bouquetrequest
    ADD CONSTRAINT orders_bouquetrequest_product_id_fb108dc5_fk_catalog_product_id FOREIGN KEY (product_id) REFERENCES public.catalog_product(id) DEFERRABLE INITIALLY DEFERRED;


--
-- Name: orders_bouquetrequest orders_bouquetrequest_user_id_63c56637_fk_auth_user_id; Type: FK CONSTRAINT; Schema: public; Owner: -
--

ALTER TABLE ONLY public.orders_bouquetrequest
    ADD CONSTRAINT orders_bouquetrequest_user_id_63c56637_fk_auth_user_id FOREIGN KEY (user_id) REFERENCES public.auth_user(id) DEFERRABLE INITIALLY DEFERRED;


--
-- PostgreSQL database dump complete
--

\unrestrict l1xeeOmk3cUSu2lXRjwdM7ygFaEF17hbaRMkxEHWjabm3UhI6cFGc43syx0wBYY

