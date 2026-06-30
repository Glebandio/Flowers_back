import { DeleteOutlined, EditOutlined, PlusOutlined } from "@ant-design/icons";
import {
  Button,
  Card,
  Form,
  InputNumber,
  Modal,
  Popconfirm,
  Select,
  Space,
  Table,
  Tabs,
  Typography,
  message
} from "antd";
import { useEffect, useMemo, useState } from "react";
import { inventoryApi, productApi, storeApi } from "../api/resources";

export default function InventoryPage() {
  const [items, setItems] = useState([]);
  const [products, setProducts] = useState([]);
  const [stores, setStores] = useState([]);
  const [activeStore, setActiveStore] = useState("all");
  const [editing, setEditing] = useState(null);
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [form] = Form.useForm();
  const [messageApi, contextHolder] = message.useMessage();

  const load = async () => {
    setLoading(true);
    try {
      const [inventoryResponse, productsResponse, storesResponse] = await Promise.all([
        inventoryApi.list(),
        productApi.list(),
        storeApi.list()
      ]);
      setItems(inventoryResponse.data);
      setProducts(productsResponse.data);
      setStores(storesResponse.data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const filteredItems = useMemo(() => {
    if (activeStore === "all") return items;
    return items.filter((item) => item.store === Number(activeStore));
  }, [items, activeStore]);

  const tabs = [
    { key: "all", label: "Все точки" },
    ...stores.map((store) => ({ key: String(store.id), label: store.name }))
  ];

  const submit = async () => {
    const values = await form.validateFields();
    if (editing) {
      await inventoryApi.update(editing.id, values);
      messageApi.success("Остаток обновлен");
    } else {
      await inventoryApi.create(values);
      messageApi.success("Остаток создан");
    }
    setOpen(false);
    setEditing(null);
    form.resetFields();
    load();
  };

  const startEdit = (record) => {
    setEditing(record);
    form.setFieldsValue(record);
    setOpen(true);
  };

  return (
    <>
      {contextHolder}
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Остатки</Typography.Title>
          <Typography.Text type="secondary">Раздельный учет товаров по каждой торговой точке.</Typography.Text>
        </Space>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => setOpen(true)}>
          Добавить остаток
        </Button>
      </div>
      <Card>
        <Tabs activeKey={activeStore} onChange={setActiveStore} items={tabs} />
        <Table
          rowKey="id"
          dataSource={filteredItems}
          loading={loading}
          columns={[
            { title: "Точка", dataIndex: "store_name" },
            { title: "Товар", dataIndex: "product_name" },
            {
              title: "Количество",
              dataIndex: "quantity",
              sorter: (a, b) => a.quantity - b.quantity,
              render: (value, record) => (
                <span className={record.is_low_stock ? "stock-warning" : ""}>{value}</span>
              )
            },
            { title: "Порог малого остатка", dataIndex: "low_stock_threshold" },
            {
              title: "",
              align: "right",
              render: (_, record) => (
                <Space>
                  <Button icon={<EditOutlined />} onClick={() => startEdit(record)} />
                  <Popconfirm title="Удалить остаток?" onConfirm={() => inventoryApi.remove(record.id).then(load)}>
                    <Button danger icon={<DeleteOutlined />} />
                  </Popconfirm>
                </Space>
              )
            }
          ]}
        />
      </Card>

      <Modal
        title={editing ? "Редактировать остаток" : "Новый остаток"}
        open={open}
        onCancel={() => {
          setOpen(false);
          setEditing(null);
          form.resetFields();
        }}
        onOk={submit}
        okText="Сохранить"
      >
        <Form form={form} layout="vertical" initialValues={{ quantity: 0, low_stock_threshold: 5 }}>
          <Form.Item name="store" label="Точка" rules={[{ required: true }]}>
            <Select options={stores.map((store) => ({ value: store.id, label: store.name }))} />
          </Form.Item>
          <Form.Item name="product" label="Товар" rules={[{ required: true }]}>
            <Select
              showSearch
              optionFilterProp="label"
              options={products.map((product) => ({ value: product.id, label: product.name }))}
            />
          </Form.Item>
          <Form.Item name="quantity" label="Количество" rules={[{ required: true }]}>
            <InputNumber min={0} style={{ width: "100%" }} />
          </Form.Item>
          <Form.Item name="low_stock_threshold" label="Порог малого остатка" rules={[{ required: true }]}>
            <InputNumber min={0} style={{ width: "100%" }} />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
}
