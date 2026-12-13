import {
  AppstoreOutlined,
  BarChartOutlined,
  EnvironmentOutlined,
  FileTextOutlined,
  FireOutlined,
  InboxOutlined,
  LogoutOutlined,
  ProductOutlined,
  ShopOutlined
} from "@ant-design/icons";
import { Button, Layout, Menu, Space, Typography } from "antd";
import { Navigate, Route, Routes, useLocation, useNavigate } from "react-router-dom";
import { BrowserRouter } from "react-router-dom";
import AnalyticsPage from "./pages/AnalyticsPage.jsx";
import BouquetRequestsPage from "./pages/BouquetRequestsPage.jsx";
import CategoriesPage from "./pages/CategoriesPage.jsx";
import ContentPage from "./pages/ContentPage.jsx";
import InventoryPage from "./pages/InventoryPage.jsx";
import LoginPage from "./pages/LoginPage.jsx";
import ProductsPage from "./pages/ProductsPage.jsx";
import ShowcasePage from "./pages/ShowcasePage.jsx";
import StoresPage from "./pages/StoresPage.jsx";

const { Header, Sider, Content } = Layout;

const menuItems = [
  { key: "/", icon: <BarChartOutlined />, label: "Аналитика" },
  { key: "/products", icon: <ProductOutlined />, label: "Товары" },
  { key: "/showcase", icon: <FireOutlined />, label: "Витрина" },
  { key: "/categories", icon: <AppstoreOutlined />, label: "Категории" },
  { key: "/content", icon: <FileTextOutlined />, label: "Контент" },
  { key: "/inventory", icon: <InboxOutlined />, label: "Остатки" },
  { key: "/stores", icon: <EnvironmentOutlined />, label: "Точки" },
  { key: "/requests", icon: <ShopOutlined />, label: "Заявки" }
];

function isAuthenticated() {
  return Boolean(localStorage.getItem("flowers_access_token"));
}

function ProtectedLayout() {
  const navigate = useNavigate();
  const location = useLocation();
  const user = JSON.parse(localStorage.getItem("flowers_admin_user") || "{}");

  if (!isAuthenticated()) {
    return <Navigate to="/login" replace />;
  }

  const logout = () => {
    localStorage.removeItem("flowers_access_token");
    localStorage.removeItem("flowers_refresh_token");
    localStorage.removeItem("flowers_admin_user");
    navigate("/login");
  };

  return (
    <Layout className="admin-shell">
      <Sider width={250} className="admin-sider">
        <div className="brand">
          <div className="brand-mark">F</div>
          <div>
            <Typography.Title level={4}>Flowers Admin</Typography.Title>
            <Typography.Text>Управление магазином</Typography.Text>
          </div>
        </div>
        <Menu
          theme="dark"
          mode="inline"
          selectedKeys={[location.pathname]}
          items={menuItems}
          onClick={({ key }) => navigate(key)}
        />
      </Sider>
      <Layout>
        <Header className="admin-header">
          <Space direction="vertical" size={0}>
            <Typography.Text type="secondary">Административная панель</Typography.Text>
            <Typography.Title level={3}>Цветочный магазин</Typography.Title>
          </Space>
          <Space>
            <Typography.Text>{user.phone || "Администратор"}</Typography.Text>
            <Button icon={<LogoutOutlined />} onClick={logout}>
              Выйти
            </Button>
          </Space>
        </Header>
        <Content className="admin-content">
          <Routes>
            <Route path="/" element={<AnalyticsPage />} />
            <Route path="/products" element={<ProductsPage />} />
            <Route path="/showcase" element={<ShowcasePage />} />
            <Route path="/categories" element={<CategoriesPage />} />
            <Route path="/content" element={<ContentPage />} />
            <Route path="/inventory" element={<InventoryPage />} />
            <Route path="/stores" element={<StoresPage />} />
            <Route path="/requests" element={<BouquetRequestsPage />} />
          </Routes>
        </Content>
      </Layout>
    </Layout>
  );
}

export default function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/*" element={<ProtectedLayout />} />
      </Routes>
    </BrowserRouter>
  );
}
