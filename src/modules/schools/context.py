class CurrentSchoolDTO(BaseModel):
    user: UserEntity | None = Field(None)
    school: SchoolsEntity | None = Field(None)
