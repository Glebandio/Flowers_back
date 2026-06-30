import { EditOutlined } from "@ant-design/icons";
import { Button, Card, Form, Image, Input, Modal, Select, Space, Table, Tag, Typography, message } from "antd";
import dayjs from "dayjs";
import { useEffect, useState } from "react";
import { imageUrl } from "../api/client";
import { bouquetRequestApi } from "../api/resources";

const statusOptions = [
  { value: "new", label: "Новая", color: "blue" },
  { value: "in_progress", label: "В работе", color: "orange" },
  { value: "approved", label: "Согласована", color: "green" },
  { value: "done", label: "Выполнена", color: "purple" },
  { value: "cancelled", label: "Отменена", color: "red" }
];

function statusMeta(value) {
  return statusOptions.find((item) => item.value === value) || statusOptions[0];
}

export default function BouquetRequestsPage() {
  const [items, setItems] = useState([]);
  const [status, setStatus] = useState();
  const [editing, setEditing] = useState(null);
  const [open, setOpen] = useState(false);
  const [loading, setLoading] = useState(false);
  const [form] = Form.useForm();
  const [messageApi, contextHolder] = message.useMessage();

  const load = async () => {
    setLoading(true);
    try {
      const { data } = await bouquetRequestApi.list(status ? { status } : {});
      setItems(data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, [status]);

  const startEdit = (record) => {
    setEditing(record);
    form.setFieldsValue({ status: record.status, admin_note: record.admin_note });
    setOpen(true);
  };

  const submit = async () => {
    const values = await form.validateFields();
    await bouquetRequestApi.update(editing.id, values);
    messageApi.success("Заявка обновлена");
    setOpen(false);
    setEditing(null);
    form.resetFields();
    load();
  };

  return (
    <>
      {contextHolder}
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Заявки на букеты</Typography.Title>
          <Typography.Text type="secondary">Пожелания клиентов, бюджет, фото-примеры и статусы обработки.</Typography.Text>
        </Space>
        <Select
          allowClear
          placeholder="Фильтр по статусу"
          style={{ width: 220 }}
          options={statusOptions.map(({ value, label }) => ({ value, label }))}
          onChange={setStatus}
        />
      </div>
      <Card>
        <Table
          rowKey="id"
          dataSource={items}
          loading={loading}
          scroll={{ x: 1100 }}
          columns={[
            { title: "Клиент", dataIndex: "customer_name" },
            { title: "Телефон", dataIndex: "phone" },
            { title: "Товар", dataIndex: "product_name", render: (value) => value || "Индивидуальный букет" },
            { title: "Кол-во", dataIndex: "quantity", width: 90 },
            {
              title: "Статус",
              dataIndex: "status",
              render: (value) => {
                const meta = statusMeta(value);
                return <Tag color={meta.color}>{meta.label}</Tag>;
              }
            },
            { title: "Бюджет", dataIndex: "budget", render: (value) => (value ? `${value} ₽` : "Не указан") },
            {
              title: "Дата получения",
              dataIndex: "preferred_pickup_at",
              render: (value) => (value ? dayjs(value).format("DD.MM.YYYY HH:mm") : "Не указана")
            },
            {
              title: "Пожелания",
              dataIndex: "comment",
              width: 360,
              render: (value) => <Typography.Paragraph style={{ margin: 0, whiteSpace: "pre-wrap" }}>{value}</Typography.Paragraph>
            },
            {
              title: "Фото",
              dataIndex: "photo",
              render: (value) => (value ? <Image src={imageUrl(value)} className="product-image" /> : "Нет")
            },
            {
              title: "",
              align: "right",
              render: (_, record) => <Button icon={<EditOutlined />} onClick={() => startEdit(record)} />
            }
          ]}
        />
      </Card>

      <Modal title="Обработка заявки" open={open} onCancel={() => setOpen(false)} onOk={submit} okText="Сохранить">
        <Form form={form} layout="vertical">
          <Form.Item name="status" label="Статус" rules={[{ required: true }]}>
            <Select options={statusOptions.map(({ value, label }) => ({ value, label }))} />
          </Form.Item>
          <Form.Item name="admin_note" label="Заметка администратора">
            <Input.TextArea rows={4} />
          </Form.Item>
        </Form>
      </Modal>
    </>
  );
}
