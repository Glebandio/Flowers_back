import { LockOutlined, PhoneOutlined } from "@ant-design/icons";
import { Button, Card, Form, Input, Typography, message } from "antd";
import { useNavigate } from "react-router-dom";
import { authApi } from "../api/resources";

export default function LoginPage() {
  const navigate = useNavigate();
  const [messageApi, contextHolder] = message.useMessage();

  const onFinish = async (values) => {
    try {
      const { data } = await authApi.login(values);
      if (!data.user?.is_staff) {
        messageApi.error("У этого пользователя нет прав администратора.");
        return;
      }
      localStorage.setItem("flowers_access_token", data.access);
      localStorage.setItem("flowers_refresh_token", data.refresh);
      localStorage.setItem("flowers_admin_user", JSON.stringify(data.user));
      navigate("/");
    } catch (error) {
      messageApi.error(error.response?.data?.non_field_errors?.[0] || "Не удалось войти.");
    }
  };

  return (
    <div className="login-page">
      {contextHolder}
      <div className="login-panel">
        <Typography.Title level={2}>Вход в админку</Typography.Title>
        <Typography.Paragraph type="secondary">
          Используйте номер телефона и пароль администратора.
        </Typography.Paragraph>
        <Card>
          <Form layout="vertical" size="large" onFinish={onFinish}>
            <Form.Item name="phone" label="Телефон" rules={[{ required: true, message: "Введите телефон" }]}>
              <Input prefix={<PhoneOutlined />} placeholder="+79990000000" />
            </Form.Item>
            <Form.Item name="password" label="Пароль" rules={[{ required: true, message: "Введите пароль" }]}>
              <Input.Password prefix={<LockOutlined />} placeholder="Пароль" />
            </Form.Item>
            <Button type="primary" htmlType="submit" block>
              Войти
            </Button>
          </Form>
        </Card>
      </div>
      <div className="login-visual">
        <div>
          <Typography.Title>Flowers Admin</Typography.Title>
          <Typography.Paragraph>
            Каталог, остатки по точкам, заявки клиентов и аналитика магазина в одном интерфейсе.
          </Typography.Paragraph>
        </div>
      </div>
    </div>
  );
}
