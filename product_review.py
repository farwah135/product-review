from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

# In-memory storage
reviews = []
review_id_counter = 1

# Pydantic models
class ReviewBase(BaseModel):
    product_name: str
    reviewer: str
    rating: int
    comment: str

class Review(ReviewBase):
    id: int

@app.post("/reviews/", response_model=Review)
def create_review(review: ReviewBase):
    global review_id_counter
    new_review = Review(id=review_id_counter, **review.dict())
    reviews.append(new_review)
    review_id_counter += 1
    return new_review

@app.get("/reviews/", response_model=List[Review])
def get_reviews():
    return reviews

@app.get("/reviews/{review_id}", response_model=Review)
def get_review(review_id: int):
    for review in reviews:
        if review.id == review_id:
            return review
    raise HTTPException(status_code=404, detail="Review not found")

@app.put("/reviews/{review_id}", response_model=Review)
def update_review(review_id: int, updated: ReviewBase):
    for index, review in enumerate(reviews):
        if review.id == review_id:
            updated_review = Review(id=review_id, **updated.dict())
            reviews[index] = updated_review
            return updated_review
    raise HTTPException(status_code=404, detail="Review not found")

@app.delete("/reviews/{review_id}")
def delete_review(review_id: int):
    for index, review in enumerate(reviews):
        if review.id == review_id:
            reviews.pop(index)
            return {"message": "Review deleted"}
    raise HTTPException(status_code=404, detail="Review not found")