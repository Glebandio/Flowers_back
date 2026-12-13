import {
  FireOutlined,
  ReloadOutlined,
  StarOutlined,
  ThunderboltOutlined
} from "@ant-design/icons";
import {
  Alert,
  Button,
  Card,
  Col,
  Empty,
  Image,
  Input,
  Row,
  Segmented,
  Space,
  Spin,
  Switch,
  Table,
  Tag,
  Typography,
  message
} from "antd";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { imageUrl } from "../api/client";
import { productApi } from "../api/resources";

/**
 * Витрина: управление ручными флагами «Бестселлер» и «Новинка».
 *
 * Эти поля НЕ приходят из Posiflora — их можно ставить только здесь
 * (или в Django-админке). Синхронизация их не перезаписывает.
 */

const VIEW_ALL = "all";
const VIEW_BEST = "bestseller";
const VIEW_NEW = "is_new";

function ProductThumb({ value }) {
  if (!value) {
    return <div className="product-image" />;
  }
  return (
    <Image
      src={imageUrl(value)}
      width={56}
      height={56}
      style={{ objectFit: "cover", borderRadius: 8 }}
    />
  );
}

export default function ShowcasePage() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [savingIds, setSavingIds] = useState({});
  const [view, setView] = useState(VIEW_ALL);
  const [search, setSearch] = useState("");
  const [messageApi, contextHolder] = message.useMessage();
  const searchTimer = useRef(null);

  const load = useCallback(async () => {
    setLoading(true);
    try {
      const { data } = await productApi.list(search ? { search } : {});
      setItems(data);
    } catch {
      messageApi.error("Не удалось загрузить товары");
    } finally {
      setLoading(false);
    }
  }, [search, messageApi]);

  useEffect(() => {
    load();
  }, [load]);

  const onSearchChange = (value) => {
    if (searchTimer.current) clearTimeout(searchTimer.current);
    searchTimer.current = setTimeout(() => setSearch(value.trim()), 350);
  };

  // Оптимистично переключаем флаг, затем сохраняем на сервере.
  const toggleFlag = async (record, field, value) => {
    const id = record.id;
    setItems((prev) => prev.map((item) => (item.id === id ? { ...item, [field]: value } : item)));
    setSavingIds((prev) => ({ ...prev, [id]: true }));
    try {
      await productApi.setShowcaseFlags(record.slug, { [field]: value });
    } catch {
      // Откатываем при ошибке
      setItems((prev) => prev.map((item) => (item.id === id ? { ...item, [field]: !value } : item)));
      messageApi.error("Не удалось сохранить. Попробуйте ещё раз.");
    } finally {
      setSavingIds((prev) => {
        const next = { ...prev };
        delete next[id];
        return next;
      });
    }
  };

  const counts = useMemo(
    () => ({
      total: items.length,
      bestseller: items.filter((item) => item.bestseller).length,
      is_new: items.filter((item) => item.is_new).length
    }),
    [items]
  );

  const filtered = useMemo(() => {
    if (view === VIEW_BEST) return items.filter((item) => item.bestseller);
    if (view === VIEW_NEW) return items.filter((item) => item.is_new);
    return items;
  }, [items, view]);

  const columns = [
    {
      title: "Фото",
      dataIndex: "image_url",
      width: 84,
      render: (value) => <ProductThumb value={value} />
    },
    {
      title: "Товар",
      dataIndex: "name",
      render: (value, record) => (
        <Space direction="vertical" size={0}>
          <Typography.Text strong>{value}</Typography.Text>
          <Typography.Text type="secondary" style={{ fontSize: 12 }}>
            {record.category_names?.join(", ") || "Без категории"}
          </Typography.Text>
        </Space>
      )
    },
    {
      title: "Цена",
      dataIndex: "price",
      width: 120,
      render: (value) => `${Number(value).toLocaleString("ru-RU")} ₽`
    },
    {
      title: (
        <Space size={4}>
          <FireOutlined style={{ color: "#fa541c" }} />
          Бестселлер
        </Space>
      ),
      dataIndex: "bestseller",
      width: 150,
      align: "center",
      render: (value, record) => (
        <Switch
          checked={value}
          loading={Boolean(savingIds[record.id])}
          onChange={(checked) => toggleFlag(record, "bestseller", checked)}
          checkedChildren="да"
          unCheckedChildren="нет"
        />
      )
    },
    {
      title: (
        <Space size={4}>
          <ThunderboltOutlined style={{ color: "#1677ff" }} />
          Новинка
        </Space>
      ),
      dataIndex: "is_new",
      width: 140,
      align: "center",
      render: (value, record) => (
        <Switch
          checked={value}
          loading={Boolean(savingIds[record.id])}
          onChange={(checked) => toggleFlag(record, "is_new", checked)}
          checkedChildren="да"
          unCheckedChildren="нет"
        />
      )
    },
    {
      title: "В каталоге",
      dataIndex: "is_active",
      width: 110,
      align: "center",
      render: (value) => (value ? <Tag color="green">активен</Tag> : <Tag>скрыт</Tag>)
    }
  ];

  return (
    <>
      {contextHolder}
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Витрина</Typography.Title>
          <Typography.Text type="secondary">
            Отметьте товары как «Бестселлер» и «Новинка». Эти флаги задаются вручную и не
            перезаписываются синхронизацией с Posiflora.
          </Typography.Text>
        </Space>
        <Button icon={<ReloadOutlined />} onClick={load} loading={loading}>
          Обновить
        </Button>
      </div>

      <Row gutter={16} style={{ marginBottom: 16 }}>
        <Col xs={24} sm={8}>
          <Card size="small">
            <Space>
              <StarOutlined style={{ fontSize: 20, color: "#8c8c8c" }} />
              <Space direction="vertical" size={0}>
                <Typography.Text type="secondary">Всего товаров</Typography.Text>
                <Typography.Title level={3} style={{ margin: 0 }}>
                  {counts.total}
                </Typography.Title>
              </Space>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card size="small">
            <Space>
              <FireOutlined style={{ fontSize: 20, color: "#fa541c" }} />
              <Space direction="vertical" size={0}>
                <Typography.Text type="secondary">Бестселлеров</Typography.Text>
                <Typography.Title level={3} style={{ margin: 0, color: "#fa541c" }}>
                  {counts.bestseller}
                </Typography.Title>
              </Space>
            </Space>
          </Card>
        </Col>
        <Col xs={24} sm={8}>
          <Card size="small">
            <Space>
              <ThunderboltOutlined style={{ fontSize: 20, color: "#1677ff" }} />
              <Space direction="vertical" size={0}>
                <Typography.Text type="secondary">Новинок</Typography.Text>
                <Typography.Title level={3} style={{ margin: 0, color: "#1677ff" }}>
                  {counts.is_new}
                </Typography.Title>
              </Space>
            </Space>
          </Card>
        </Col>
      </Row>

      <Card>
        <div className="toolbar">
          <Segmented
            value={view}
            onChange={setView}
            options={[
              { label: `Все (${counts.total})`, value: VIEW_ALL },
              { label: `Бестселлеры (${counts.bestseller})`, value: VIEW_BEST },
              { label: `Новинки (${counts.is_new})`, value: VIEW_NEW }
            ]}
          />
          <Input.Search
            allowClear
            placeholder="Поиск по названию"
            style={{ maxWidth: 320 }}
            onChange={(event) => onSearchChange(event.target.value)}
            onSearch={(value) => setSearch(value.trim())}
          />
        </div>

        {!loading && filtered.length === 0 ? (
          <Empty description="Ничего не найдено" />
        ) : (
          <Spin spinning={loading}>
            <Table
              rowKey="id"
              dataSource={filtered}
              columns={columns}
              scroll={{ x: 820 }}
              pagination={{
                pageSize: 20,
                showSizeChanger: true,
                showTotal: (total) => `Всего: ${total}`
              }}
            />
          </Spin>
        )}
      </Card>

      <Alert
        style={{ marginTop: 16 }}
        type="info"
        showIcon
        message="Как это работает"
        description="Флаги «Бестселлер» и «Новинка» хранятся отдельно от данных Posiflora. Синхронизация с Posiflora их не меняет. Изменения сразу применяются на сайте в разделах «Хиты продаж» и «Новинки»."
      />
    </>
  );
}
