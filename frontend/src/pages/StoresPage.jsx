import { DeleteOutlined, EditOutlined, PlusOutlined } from "@ant-design/icons";
import { Button, Card, Form, Input, Modal, Popconfirm, Space, Switch, Table, Typography, message } from "antd";
import { useEffect, useState } from "react";
import { storeApi } from "../api/resources";

export default function StoresPage() {
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [editing, setEditing] = useState(null);
  const [open, setOpen] = useState(false);
  const [form] = Form.useForm();
  const [messageApi, contextHolder] = message.useMessage();

  const load = async () => {
    setLoading(true);
    try {
      const { data } = await storeApi.list();
      setItems(data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const submit = async () => {
    const values = await form.validateFields();
    if (editing) {
      await storeApi.update(editing.id, values);
      messageApi.success("Точка обновлена");
    } else {
      await storeApi.create(values);
      messageApi.success("Точка создана");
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
          <Typography.Title level={2}>Точки продаж</Typography.Title>
          <Typography.Text type="secondary">Адреса, телефоны и активность торговых точек.</Typography.Text>
        </Space>
        <Button type="primary" icon={<PlusOutlined />} onClick={() => setOpen(true)}>
          Добавить точку
        </Button>
      </div>
      <Card>
        <Table
          rowKey="id"
          dataSource={items}
          loading={loading}
          columns={[
            { title: "Название", dataIndex: "name" },
            { title: "Адрес", dataIndex: "address" },
            { title: "Телефон", dataIndex: "phone" },
            { title: "Активна", dataIndex: "is_active", render: (value) => <Switch checked={value} disabled /> },
            {
              title: "",
              align: "right",
              render: (_, record) => (
                <Space>
                  <Button icon={<EditOutlined />} onClick={() => startEdit(record)} />
                  <Popconfirm title="Удалить точку?" onConfirm={() => storeApi.remove(record.id).then(load)}>
                    <Button danger icon={<DeleteOutlined />} />
                  </Popconfirm>
                </Space>
              )
            }
          ]}
        />
      </Card>

      <Modal
        title={editing ? "Редактировать точку" : "Новая точка"}
        open={open}
        onCancel={() => {
          setOpen(false);
          setEditing(null);
          form.resetFields();
        }}
        onOk={submit}
        okText="Сохранить"
      >
        <Form form={form} layout="vertical" initialValues={{ is_active: true }}>
          <Form.Item name="name" label="Название" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="address" label="Адрес" rules={[{ required: true }]}>
            <Input />
          </Form.Item>
          <Form.Item name="phone" label="Телефон">
            <Input />
          </Form.Item>
          <Form.Item name="is_active" label="Активна" valuePropName="checked">
            <Switch />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
}
