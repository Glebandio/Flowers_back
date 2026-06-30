import { Column, Pie } from "@ant-design/charts";
import { Card, Col, Row, Select, Space, Statistic, Table, Typography } from "antd";
import { useEffect, useMemo, useState } from "react";
import { analyticsApi } from "../api/resources";

export default function AnalyticsPage() {
  const [days, setDays] = useState(30);
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(false);

  const load = async () => {
    setLoading(true);
    try {
      const response = await analyticsApi.summary(days);
      setData(response.data);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    load();
  }, [days]);

  const inventoryByStore = useMemo(() => {
    const totals = {};
    (data?.inventory || []).forEach((item) => {
      totals[item.store__name] = (totals[item.store__name] || 0) + item.quantity;
    });
    return Object.entries(totals).map(([store, quantity]) => ({ store, quantity }));
  }, [data]);

  const topProducts = (data?.top_products || []).map((item) => ({
    product: item.product__name,
    views: item.views
  }));

  return (
    <>
      <div className="page-title">
        <Space direction="vertical" size={2}>
          <Typography.Title level={2}>Аналитика</Typography.Title>
          <Typography.Text type="secondary">Визиты, просмотры товаров и состояние склада.</Typography.Text>
        </Space>
        <Select
          value={days}
          onChange={setDays}
          options={[
            { value: 7, label: "7 дней" },
            { value: 30, label: "30 дней" },
            { value: 90, label: "90 дней" },
            { value: 365, label: "365 дней" }
          ]}
        />
      </div>

      <Row gutter={[16, 16]}>
        <Col xs={24} sm={12} lg={6}>
          <Card className="metric-card" loading={loading}>
            <Statistic title="Визиты" value={data?.site_visits || 0} />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card className="metric-card" loading={loading}>
            <Statistic title="Просмотры товаров" value={data?.product_views || 0} />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card className="metric-card" loading={loading}>
            <Statistic title="Уникальные IP" value={data?.unique_visitors_by_ip || 0} />
          </Card>
        </Col>
        <Col xs={24} sm={12} lg={6}>
          <Card className="metric-card" loading={loading}>
            <Statistic title="Товаров в каталоге" value={data?.products_total || 0} />
          </Card>
        </Col>
        <Col xs={24} lg={14}>
          <Card title="Самые просматриваемые товары" className="chart-card" loading={loading}>
            <Column data={topProducts} xField="product" yField="views" height={270} color="#0f766e" />
          </Card>
        </Col>
        <Col xs={24} lg={10}>
          <Card title="Остатки по точкам" className="chart-card" loading={loading}>
            <Pie
              data={inventoryByStore}
              angleField="quantity"
              colorField="store"
              height={270}
              label={{ text: "quantity", style: { fontWeight: 600 } }}
            />
          </Card>
        </Col>
        <Col span={24}>
          <Card title="Складская сводка">
            <Table
              rowKey={(record) => `${record.store_id}-${record.product_id}`}
              dataSource={data?.inventory || []}
              loading={loading}
              pagination={{ pageSize: 8 }}
              columns={[
                { title: "Точка", dataIndex: "store__name" },
                { title: "Товар", dataIndex: "product__name" },
                { title: "Количество", dataIndex: "quantity", sorter: (a, b) => a.quantity - b.quantity }
              ]}
            />
          </Card>
        </Col>
      </Row>
    </>
  );
}
