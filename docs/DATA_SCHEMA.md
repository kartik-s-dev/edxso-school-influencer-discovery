# Input JSON schema (practical)

Supply exactly five post objects in a top-level `posts` array. Each post requires `post_url`, `author`, `date`, `snippet`, and may contain a `commenters` array. Each commenter requires `profile_url`; `name`, `role`, `organisation`, `location`, and `bio` are optional. A commenter appearing on multiple posts is deduplicated by `profile_url`, and every source post URL is retained in `commented_on_posts`.

```json
{
  "posts": [
    {
      "post_url": "https://www.linkedin.com/posts/...",
      "author": "Author name",
      "date": "2026-11-28",
      "snippet": "Short post text",
      "commenters": [
        {
          "name": "Person name",
          "profile_url": "https://www.linkedin.com/in/...",
          "role": "School Director",
          "organisation": "Example School Group",
          "location": "Delhi, India",
          "bio": "Professional summary, if lawfully available"
        }
      ]
    }
  ]
}
```

Only submit information obtained through an authorised API/provider, a user export, or manual supply permitted by LinkedIn and applicable law. Do not fill unknown fields with guesses. The bundled `sample_dataset.json` is synthetic test data using reserved `example.invalid` URLs and is not a real-world dataset.
