import reflex as rx

config = rx.Config(
    app_name="WEB_APP_PYTHON",
    plugins=[
        rx.plugins.SitemapPlugin(),
        rx.plugins.TailwindV4Plugin(),
    ],
)