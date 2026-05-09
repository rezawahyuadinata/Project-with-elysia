import { Elysia, t } from "elysia";

const app = new Elysia()
  // A simple health check route
  .get("/", () => {
    return { status: "OK", message: "API is running successfully!" };
  })

  // Grouping routes under the '/api' prefix
  .group("/api", (app) =>
    app

      // GET: Fetch a list of items
      .get("/items", () => {
        // Logic to fetch from your database goes here
        const data = [
          { id: 1, name: "Item One", price: 150000 },
          { id: 2, name: "Item Two", price: 250000 },
        ];
        return { success: true, data: data };
      })

      // POST: Create a new item with Type Validation
      .post(
        "/items",
        ({ body }) => {
          // Because of Elysia's type validation, 'body' is guaranteed
          // to have a 'name' and 'price'. You can safely save it to your database.
          return {
            success: true,
            message: "Item created successfully!",
            data: body,
          };
        },
        {
          // This validates the incoming JSON request body automatically
          body: t.Object({
            name: t.String(),
            price: t.Numeric(),
          }),
        },
      ),
  )
  .listen(3000);

console.log(
  `🦊 Elysia API is running at ${app.server?.hostname}:${app.server?.port}`,
);
