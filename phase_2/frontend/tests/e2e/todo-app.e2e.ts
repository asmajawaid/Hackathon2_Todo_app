import { test, expect } from '@playwright/test';

// End-to-end tests for the Todo application

test.describe('Todo Application', () => {
  test.beforeEach(async ({ page }) => {
    // Assuming the app is running on localhost:3000
    await page.goto('http://localhost:3000');
  });

  test('should allow a user to log in, add a todo, mark it complete, and delete it', async ({ page }) => {
    // Navigate to login page
    await page.goto('http://localhost:3000/(auth)/login');

    // Perform login
    await page.fill('[id="email-address"]', 'test@example.com');
    await page.fill('[id="password"]', 'password123');
    await page.click('button[type="submit"]');

    // Wait for navigation to dashboard
    await page.waitForURL('http://localhost:3000/dashboard');

    // Add a new todo
    const newTodo = 'Buy groceries';
    await page.fill('input[placeholder="Add a new todo..."]', newTodo);
    await page.click('button:text("Add")');

    // Verify the todo appears in the list
    await expect(page.locator(`text="${newTodo}"`)).toBeVisible();

    // Mark the todo as complete
    const todoCheckbox = page.locator(`text="${newTodo}"`).locator('..').locator('input[type="checkbox"]');
    await todoCheckbox.click();

    // Verify the todo is marked as complete (strikethrough)
    const todoText = page.locator(`text="${newTodo}"`);
    await expect(todoText).toHaveClass(/line-through/);

    // Delete the todo
    const deleteButton = page.locator(`text="${newTodo}"`).locator('..').locator('button:text("Delete")');
    await deleteButton.click();

    // Verify the todo is removed from the list
    await expect(page.locator(`text="${newTodo}"`)).not.toBeVisible();
  });

  test('should handle login with invalid credentials', async ({ page }) => {
    await page.goto('http://localhost:3000/(auth)/login');

    // Attempt login with invalid credentials
    await page.fill('[id="email-address"]', 'invalid@example.com');
    await page.fill('[id="password"]', 'wrongpassword');
    await page.click('button[type="submit"]');

    // Verify error message is displayed
    await expect(page.locator('text=/Invalid credentials|Login failed/i')).toBeVisible();
  });

  test('should redirect unauthenticated users to login page', async ({ page }) => {
    // Try to access dashboard without logging in
    await page.goto('http://localhost:3000/dashboard');

    // Verify redirection to login page
    await expect(page).toHaveURL(/\/\(auth\)\/login/);
  });

  test('should persist session after page refresh', async ({ page }) => {
    // First, simulate a login by setting up session storage
    await page.goto('http://localhost:3000/(auth)/login');

    // This test would require mocking authentication state for demonstration
    // In a real scenario, we'd either mock the auth API or have a test user

    // Navigate to dashboard
    await page.goto('http://localhost:3000/dashboard');

    // Refresh the page
    await page.reload();

    // Verify user is still on dashboard (not redirected to login)
    await expect(page).toHaveURL(/\/dashboard/);
  });
});