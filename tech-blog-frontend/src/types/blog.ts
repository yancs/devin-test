export interface Tag {
  id: string
  name: string
}

export interface Category {
  id: string
  name: string
  description?: string
}

export interface BlogPost {
  id: string
  title: string
  content: string
  excerpt: string
  author: string
  created_at: string
  updated_at: string
  published: boolean
  category_id?: string
  tag_ids: string[]
}

export interface CreateBlogPost {
  title: string
  content: string
  excerpt: string
  author: string
  published?: boolean
  category_id?: string
  tag_ids?: string[]
}
