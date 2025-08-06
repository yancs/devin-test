const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export const api = {
  async getPosts(params?: { category_id?: string; tag_id?: string; published_only?: boolean }) {
    const searchParams = new URLSearchParams()
    if (params?.category_id) searchParams.append('category_id', params.category_id)
    if (params?.tag_id) searchParams.append('tag_id', params.tag_id)
    if (params?.published_only !== undefined) searchParams.append('published_only', params.published_only.toString())
    
    const response = await fetch(`${API_URL}/api/posts?${searchParams}`)
    if (!response.ok) throw new Error('Failed to fetch posts')
    return response.json()
  },

  async getPost(id: string) {
    const response = await fetch(`${API_URL}/api/posts/${id}`)
    if (!response.ok) throw new Error('Failed to fetch post')
    return response.json()
  },

  async getCategories() {
    const response = await fetch(`${API_URL}/api/categories`)
    if (!response.ok) throw new Error('Failed to fetch categories')
    return response.json()
  },

  async getCategory(id: string) {
    const response = await fetch(`${API_URL}/api/categories/${id}`)
    if (!response.ok) throw new Error('Failed to fetch category')
    return response.json()
  },

  async getTags() {
    const response = await fetch(`${API_URL}/api/tags`)
    if (!response.ok) throw new Error('Failed to fetch tags')
    return response.json()
  },

  async getTag(id: string) {
    const response = await fetch(`${API_URL}/api/tags/${id}`)
    if (!response.ok) throw new Error('Failed to fetch tag')
    return response.json()
  }
}
