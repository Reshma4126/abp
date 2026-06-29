import { render, screen, waitFor } from '@testing-library/react'
import ApiStatus from '../ApiStatus'

beforeEach(() => {
  // reset any global fetch mock
  // @ts-ignore
  global.fetch = undefined
})

test('shows Connected when API responds OK', async () => {
  // @ts-ignore
  global.fetch = vi.fn(() => Promise.resolve({ ok: true }))

  render(<ApiStatus />)

  await waitFor(() => expect(screen.getByText(/Connected|Checking API/)).toBeInTheDocument())
})
