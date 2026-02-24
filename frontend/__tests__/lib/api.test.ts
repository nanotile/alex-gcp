import { mockFetch, clearAllMocks } from '@/test-utils'
import { mockPortfolioData, mockApiError } from '@/test-utils/mockData'

// These would be actual API functions from your lib/api.ts
// Adjust imports based on your actual API structure
describe('API Client', () => {
  beforeEach(() => {
    clearAllMocks()
  })

  describe('fetchPortfolio', () => {
    it('fetches portfolio data successfully', async () => {
      mockFetch(mockPortfolioData)

      const response = await fetch('/api/portfolio')
      const data = await response.json()

      expect(data).toEqual(mockPortfolioData)
      expect(data.accounts).toHaveLength(2)
    })

    it('handles API errors', async () => {
      mockFetch(mockApiError, false)

      const response = await fetch('/api/portfolio')
      expect(response.ok).toBe(false)
    })

    it('includes authentication token', async () => {
      mockFetch(mockPortfolioData)

      await fetch('/api/portfolio', {
        headers: {
          Authorization: 'Bearer mock_token',
        },
      })

      expect(global.fetch).toHaveBeenCalledWith(
        '/api/portfolio',
        expect.objectContaining({
          headers: expect.objectContaining({
            Authorization: 'Bearer mock_token',
          }),
        })
      )
    })
  })

  describe('createAnalysisJob', () => {
    it('creates analysis job successfully', async () => {
      const newJob = { job_id: 'job_123', status: 'pending' }
      mockFetch(newJob)

      const response = await fetch('/api/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ analysis_type: 'full' }),
      })

      const data = await response.json()

      expect(data.job_id).toBe('job_123')
      expect(data.status).toBe('pending')
    })

    it('handles validation errors', async () => {
      mockFetch(
        { error: 'Invalid request', message: 'Missing required fields' },
        false
      )

      const response = await fetch('/api/analyze', {
        method: 'POST',
        body: JSON.stringify({}),
      })

      expect(response.ok).toBe(false)
    })
  })

  describe('fetchJobStatus', () => {
    it('fetches job status', async () => {
      const job = { id: 'job_123', status: 'in_progress' }
      mockFetch(job)

      const response = await fetch('/api/jobs/job_123')
      const data = await response.json()

      expect(data.id).toBe('job_123')
      expect(data.status).toBe('in_progress')
    })

    it('handles job not found', async () => {
      mockFetch({ error: 'Job not found' }, false)

      const response = await fetch('/api/jobs/nonexistent')

      expect(response.ok).toBe(false)
    })
  })
})
