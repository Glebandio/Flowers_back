import { DeleteOutlined, EditOutlined, PlusOutlined } from "@ant-design/icons";
import { Button, Card, Form, Image, Input, InputNumber, Modal, Popconfirm, Select, Space, Switch, Table, Tabs, Typography, Upload, message } from "antd";
import { useEffect, useState } from "react";
import { imageUrl } from "../api/client";
import { contentApi } from "../api/resources";

function toFormData(values) {
  const formData = new FormData();
  Object.entries(values).forEach(([key, value]) => {
    if (key === "image") return;
    if (value !== undefined && value !== null) formData.append(key, value);
  });
  const file = values.image?.[0]?.originFileObj;
  if (file) formData.append("image", file);
  return formData;
}

export default function ContentPage() {
  const [pages, setPages] = useState([]);
  const [promo, setPromo] = useState([]);
  const [advantages, setAdvantages] = useState([]);
  const [loading, setLoading] = useState(false);
  const [pageModal, setPageModal] = useState(null);
  const [promoModal, setPromoModal] = useState(null);
  const [advantageModal, setAdvantageModal] = useState(null);
  const [pageForm] = Form.useForm();
  const [promoForm] = Form.useForm();
  const [advantageForm] = Form.useForm();
  const [messageApi, contextHolder] = message.useMessage();

  const load = async () => {
    setLoading(true);
    try {
      const [pagesResponse, promoResponse, advantagesResponse] = await Promise.all([
        contentApi.pages(),
        contentApi.promoBlocks(),
        contentApi.advantages()
      ]);
      setPages(pagesResponse.data);
      setPromo(promoResponse.data);
      setAdvantages(advantagesResponse.data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, []);

  const openPage = (record) => {
    setPageModal(record);
    pageForm.setFieldsValue(record);
  };

  const savePage = async () => {
    const values = await pageForm.validateFields();
    await contentApi.updatePage(pageModal.slug, toFormData(values));
    messageApi.success("Контент страницы обновлен");
    setPageModal(null);
    load();
  };

  const openPromo = (record = null) => {
    setPromoModal(record || {});
    promoForm.setFieldsValue(record || { placement: "hero", is_active: true, sort_order: 100 });
  };

  const savePromo = async () => {
    const values = await promoForm.validateFields();
    const payload = toFormData(values);
    if (promoModal?.id) await contentApi.updatePromoBlock(promoModal.id, payload);
    else await contentApi.createPromoBlock(payload);
    messageApi.success("Промо-блок сохранен");
    setPromoModal(null);
    promoForm.resetFields();
    load();
  };

  const openAdvantage = (record = null) => {
    setAdvantageModal(record || {});
    advantageForm.setFieldsValue(record || { is_active: true, sort_order: 100 });
  };

  const saveAdvantage = async () => {
    const values = await advantageForm.validateFields();
    const payload = toFormData(values);
    if (advantageModal?.id) await contentApi.updateAdvantage(advantageModal.id, payload);
    else await contentApi.createAdvantage(payload);
    messageApi.success("Преимущество сохранено");
    setAdvantageModal(null);
    advantageForm.resetFields();
    load();
  };

  return (
    <>
      {contextHolder}
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Контент сайта</Typography.Title>
          <Typography.Text type="secondary">Управляйте текстами страниц, главным слайдером, баннерами и преимуществами.</Typography.Text>
        </Space>
      </div>
      <Tabs
        items={[
          {
            key: "pages",
            label: "Страницы",
            children: (
              <Card>
                <Table
                  rowKey="id"
                  loading={loading}
                  dataSource={pages}
                  columns={[
                    { title: "Страница", dataIndex: "page_label" },
                    { title: "Заголовок", dataIndex: "title" },
                    { title: "Активна", dataIndex: "is_active", render: (value) => <Switch checked={value} disabled /> },
                    { title: "", align: "right", render: (_, record) => <Button icon={<EditOutlined />} onClick={() => openPage(record)} /> }
                  ]}
                />
              </Card>
            )
          },
          {
            key: "promo",
            label: "Слайдеры и баннеры",
            children: (
              <Card extra={<Button type="primary" icon={<PlusOutlined />} onClick={() => openPromo()}>Добавить</Button>}>
                <Table
                  rowKey="id"
                  loading={loading}
                  dataSource={promo}
                  columns={[
                    { title: "Изображение", dataIndex: "image_url", render: (value) => (value ? <Image src={imageUrl(value)} width={72} /> : "Нет") },
                    { title: "Размещение", dataIndex: "placement" },
                    { title: "Заголовок", dataIndex: "title" },
                    { title: "Порядок", dataIndex: "sort_order" },
                    { title: "Активен", dataIndex: "is_active", render: (value) => <Switch checked={value} disabled /> },
                    {
                      title: "",
                      align: "right",
                      render: (_, record) => (
                        <Space>
                          <Button icon={<EditOutlined />} onClick={() => openPromo(record)} />
                          <Popconfirm title="Удалить промо?" onConfirm={() => contentApi.removePromoBlock(record.id).then(load)}>
                            <Button danger icon={<DeleteOutlined />} />
                          </Popconfirm>
                        </Space>
                      )
                    }
                  ]}
                />
              </Card>
            )
          },
          {
            key: "advantages",
            label: "Преимущества",
            children: (
              <Card extra={<Button type="primary" icon={<PlusOutlined />} onClick={() => openAdvantage()}>Добавить</Button>}>
                <Table
                  rowKey="id"
                  loading={loading}
                  dataSource={advantages}
                  columns={[
                    { title: "Изображение", dataIndex: "image_url", render: (value) => (value ? <Image src={imageUrl(value)} width={72} /> : "Нет") },
                    { title: "Заголовок", dataIndex: "title" },
                    { title: "Порядок", dataIndex: "sort_order" },
                    { title: "Активно", dataIndex: "is_active", render: (value) => <Switch checked={value} disabled /> },
                    {
                      title: "",
                      align: "right",
                      render: (_, record) => (
                        <Space>
                          <Button icon={<EditOutlined />} onClick={() => openAdvantage(record)} />
                          <Popconfirm title="Удалить преимущество?" onConfirm={() => contentApi.removeAdvantage(record.id).then(load)}>
                            <Button danger icon={<DeleteOutlined />} />
                          </Popconfirm>
                        </Space>
                      )
                    }
                  ]}
                />
              </Card>
            )
          }
        ]}
      />

      <Modal title="Контент страницы" open={Boolean(pageModal)} onCancel={() => setPageModal(null)} onOk={savePage} okText="Сохранить" width={760}>
        <PageForm form={pageForm} />
      </Modal>
      <Modal title={promoModal?.id ? "Редактировать промо" : "Новое промо"} open={Boolean(promoModal)} onCancel={() => setPromoModal(null)} onOk={savePromo} okText="Сохранить" width={760}>
        <PromoForm form={promoForm} />
      </Modal>
      <Modal title={advantageModal?.id ? "Редактировать преимущество" : "Новое преимущество"} open={Boolean(advantageModal)} onCancel={() => setAdvantageModal(null)} onOk={saveAdvantage} okText="Сохранить" width={760}>
        <AdvantageForm form={advantageForm} />
      </Modal>
    </>
  );
}

function UploadField() {
  return (
    <Form.Item name="image" label="Изображение" valuePropName="fileList" getValueFromEvent={(event) => event.fileList}>
      <Upload listType="picture" maxCount={1} beforeUpload={() => false}>
        <Button>Выбрать файл</Button>
      </Upload>
    </Form.Item>
  );
}

function PageForm({ form }) {
  return (
    <Form form={form} layout="vertical">
      <Form.Item name="title" label="Заголовок" rules={[{ required: true }]}>
        <Input />
      </Form.Item>
      <Form.Item name="subtitle" label="Подзаголовок">
        <Input />
      </Form.Item>
      <Form.Item name="body" label="Текст">
        <Input.TextArea rows={5} />
      </Form.Item>
      <UploadField />
      <Form.Item name="is_active" label="Активна" valuePropName="checked">
        <Switch />
      </Form.Item>
    </Form>
  );
}

function PromoForm({ form }) {
  return (
    <Form form={form} layout="vertical">
      <Form.Item name="placement" label="Размещение" rules={[{ required: true }]}>
        <Select options={[{ value: "hero", label: "Главный слайдер" }, { value: "full_width", label: "Полноэкранный баннер" }]} />
      </Form.Item>
      <Form.Item name="title" label="Заголовок" rules={[{ required: true }]}>
        <Input />
      </Form.Item>
      <Form.Item name="subtitle" label="Подзаголовок">
        <Input.TextArea rows={3} />
      </Form.Item>
      <Form.Item name="button_text" label="Текст кнопки">
        <Input />
      </Form.Item>
      <Form.Item name="button_url" label="Ссылка кнопки">
        <Input />
      </Form.Item>
      <Form.Item name="external_image_url" label="Внешняя картинка">
        <Input />
      </Form.Item>
      <UploadField />
      <Form.Item name="sort_order" label="Порядок">
        <InputNumber min={0} style={{ width: "100%" }} />
      </Form.Item>
      <Form.Item name="is_active" label="Активен" valuePropName="checked">
        <Switch />
      </Form.Item>
    </Form>
  );
}

function AdvantageForm({ form }) {
  return (
    <Form form={form} layout="vertical">
      <Form.Item name="title" label="Заголовок" rules={[{ required: true }]}>
        <Input />
      </Form.Item>
      <Form.Item name="text" label="Текст" rules={[{ required: true }]}>
        <Input.TextArea rows={4} />
      </Form.Item>
      <Form.Item name="external_image_url" label="Внешняя картинка">
        <Input />
      </Form.Item>
      <UploadField />
      <Form.Item name="sort_order" label="Порядок">
        <InputNumber min={0} style={{ width: "100%" }} />
      </Form.Item>
      <Form.Item name="is_active" label="Активно" valuePropName="checked">
        <Switch />
      </Form.Item>
    </Form>
  );
}
