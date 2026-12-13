/** @type {import('next').NextConfig} */
const nextConfig = {
  output: "standalone",
  images: {
    remotePatterns: [
      {
        protocol: "https",
        hostname: "images.unsplash.com"
      },
      {
        protocol: "https",
        hostname: "cdn.posiflora.online"
      },
      {
        protocol: "http",
        hostname: "localhost",
        port: "8000"
      },
      {
        protocol: "http",
        hostname: "api",
        port: "8000"
      },
      {
        protocol: "http",
        hostname: "109.172.36.137",
        port: "8000"
      }
    ]
  }
};

export default nextConfig;
