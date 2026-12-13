import { DeleteOutlined, EditOutlined, PlusOutlined } from "@ant-design/icons";
import {
  Button,
  Card,
  Form,
  Image,
  Input,
  InputNumber,
  Modal,
  Popconfirm,
  Select,
  Space,
  Switch,
  Table,
  Tag,
  Upload,
  Typography,
  message
} from "antd";
import { useEffect, useMemo, useState } from "react";
import { imageUrl } from "../api/client";
import { categoryApi, productApi } from "../api/resources";

const productTypes = [
  { value: "flower", label: "Цветок поштучно", color: "green" },
  { value: "bouquet", label: "Букет", color: "magenta" },
  { value: "other", label: "Другой товар", color: "blue" }
];

function typeMeta(value) {
  return productTypes.find((item) => item.value === value) || productTypes[2];
}

function buildProductPayload(values) {
  const formData = new FormData();
  Object.entries(values).forEach(([key, value]) => {
    if (key === "image") return;
    if (Array.isArray(value)) {
      value.forEach((item) => formData.append(key, item));
      return;
    }
    if (value !== undefined && value !== null) formData.append(key, value);
  });
  const file = values.image?.[0]?.originFileObj;
  if (file) formData.append("image", file);
  return formData;
}

export default function ProductsPage() {
  const [items, setItems] = useState([]);
  const [categories, setCategories] = useState([]);
  const [loading, setLoading] = useState(false);
  const [filters, setFilters] = useState({});
  const [editing, setEditing] = useState(null);
  const [open, setOpen] = useState(false);
  const [form] = Form.useForm();
  const [messageApi, contextHolder] = message.useMessage();

  const load = async () => {
    setLoading(true);
    try {
      const [productsResponse, categoriesResponse] = await Promise.all([
        productApi.list(filters),
        categoryApi.list()
      ]);
      setItems(productsResponse.data);
      setCategories(categoriesResponse.data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, [filters]);

  const categoryOptions = useMemo(
    () => categories.map((category) => ({ value: category.id, label: category.name })),
    [categories]
  );
  const submit = async () => {
    const values = await form.validateFields();
    const payload = buildProductPayload(values);
    if (editing) {
      await productApi.update(editing.slug, payload);
      messageApi.success("Товар обновлен");
    } else {
      await productApi.create(payload);
      messageApi.success("Товар создан");
    }
    setOpen(false);
    setEditing(null);
    form.resetFields();
    load();
  };

  // Быстрое переключение витринных флагов прямо из таблицы.
  const toggleFlag = async (record, field, value) => {
    setItems((prev) => prev.map((item) => (item.id === record.id ? { ...item, [field]: value } : item)));
    try {
      await productApi.setShowcaseFlags(record.slug, { [field]: value });
    } catch {
      setItems((prev) =>
        prev.map((item) => (item.id === record.id ? { ...item, [field]: !value } : item))
      );
      messageApi.error("Не удалось сохранить флаг");
    }
  };

  const startEdit = (record) => {
    setEditing(record);
    form.setFieldsValue({
      name: record.name,
      slug: record.slug,
      product_type: record.product_type,
      category: record.category,
      categories: record.categories,
      description: record.description,
      price: record.price,
      bestseller: record.bestseller,
      is_new: record.is_new,
      is_active: record.is_active
    });
    setOpen(true);
  };

  return (
    <>
      {contextHolder}
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Товары</Typography.Title>
          <Typography.Text type="secondary">Цветы поштучно, готовые букеты и дополнительные позиции.</Typography.Text>
        </Space>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => setOpen(true)}>
          Добавить товар
        </Button>
      </div>

      <Card>
        <div className="toolbar">
          <Space wrap>
            <Select
              allowClear
              placeholder="Тип товара"
              style={{ width: 190 }}
              options={productTypes.map(({ value, label }) => ({ value, label }))}
              onChange={(value) => setFilters((prev) => ({ ...prev, product_type: value }))}
            />
            <Select
              allowClear
              showSearch
              optionFilterProp="label"
              placeholder="Категория"
              style={{ width: 220 }}
              options={categories.map((category) => ({ value: category.id, label: category.name }))}
              onChange={(value) => setFilters((prev) => ({ ...prev, category: value }))}
            />
          </Space>
          <Input.Search
            allowClear
            placeholder="Поиск по названию"
            style={{ maxWidth: 320 }}
            onSearch={(value) => setFilters((prev) => ({ ...prev, search: value || undefined }))}
          />
        </div>
        <Table
          rowKey="id"
          dataSource={items}
          loading={loading}
          scroll={{ x: 960 }}
          columns={[
            {
              title: "Фото",
              dataIndex: "image",
              width: 84,
              render: (value) =>
                value ? <Image src={imageUrl(value)} className="product-image" /> : <div className="product-image" />
            },
            { title: "Название", dataIndex: "name" },
            {
              title: "Тип",
              dataIndex: "product_type",
              render: (value) => {
                const meta = typeMeta(value);
                return <Tag color={meta.color}>{meta.label}</Tag>;
              }
            },
            { title: "Категории", dataIndex: "category_names", render: (value) => value?.join(", ") || "Не указаны" },
            { title: "Цена", dataIndex: "price", render: (value) => `${value} ₽` },
            {
              title: "Общий остаток",
              render: (_, record) => record.inventory.reduce((sum, item) => sum + item.quantity, 0)
            },
            {
              title: "Бестселлер",
              dataIndex: "bestseller",
              render: (value, record) => (
                <Switch
                  checked={value}
                  onChange={(checked) => toggleFlag(record, "bestseller", checked)}
                />
              )
            },
            {
              title: "Новинка",
              dataIndex: "is_new",
              render: (value, record) => (
                <Switch checked={value} onChange={(checked) => toggleFlag(record, "is_new", checked)} />
              )
            },
            { title: "Активен", dataIndex: "is_active", render: (value) => <Switch checked={value} disabled /> },
            {
              title: "",
              align: "right",
              render: (_, record) => (
                <Space>
                  <Button icon={<EditOutlined />} onClick={() => startEdit(record)} />
                  <Popconfirm title="Удалить товар?" onConfirm={() => productApi.remove(record.slug).then(load)}>
                    <Button danger icon={<DeleteOutlined />} />
                  </Popconfirm>
                </Space>
              )
            }
          ]}
        />
      </Card>

      <Modal
        title={editing ? "Редактировать товар" : "Новый товар"}
        open={open}
        onCancel={() => {
          setOpen(false);
          setEditing(null);
          form.resetFields();
        }}
        onOk={submit}
        okText="Сохранить"
        width={720}
      >
        <Form form={form} layout="vertical" initialValues={{ product_type: "flower", is_active: true, bestseller: false, is_new: false }}>
          <Form.Item name="name" label="Название" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="slug" label="Slug">
            <Input placeholder="Можно оставить пустым" />
          </Form.Item>
          <Form.Item name="product_type" label="Тип" rules={[{ required: true }]}>
            <Select options={productTypes.map(({ value, label }) => ({ value, label }))} />
          </Form.Item>
          <Form.Item name="category" label="Основная категория">
            <Select allowClear showSearch optionFilterProp="label" options={categoryOptions} />
          </Form.Item>
          <Form.Item name="categories" label="Все категории">
            <Select allowClear mode="multiple" showSearch optionFilterProp="label" options={categoryOptions} />
          </Form.Item>
          <Form.Item name="price" label="Цена" rules={[{ required: true }]}>
            <InputNumber min={0} precision={2} style={{ width: "100%" }} addonAfter="₽" />
          </Form.Item>
          <Form.Item name="description" label="Описание">
            <Input.TextArea rows={4} />
          </Form.Item>
          <Form.Item name="image" label="Фото" valuePropName="fileList" getValueFromEvent={(event) => event.fileList}>
            <Upload listType="picture" maxCount={1} beforeUpload={() => false}>
              <Button>Выбрать фото</Button>
            </Upload>
          </Form.Item>
          <Form.Item name="bestseller" label="Бестселлер" valuePropName="checked">
            <Switch />
          </Form.Item>
          <Form.Item name="is_new" label="Новинка" valuePropName="checked">
            <Switch />
          </Form.Item>
          <Form.Item name="is_active" label="Активен" valuePropName="checked">
            <Switch />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
}
