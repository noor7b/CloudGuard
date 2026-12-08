resource "aws_s3_bucket" "insecure_bucket" {
  bucket = "cloudguard-demo-insecure-bucket-2026"

  tags = {
    Project = "CloudGuard"
    Purpose = "Security Testing"
  }
}

resource "aws_s3_bucket_public_access_block" "insecure_access" {
  bucket = aws_s3_bucket.insecure_bucket.id

block_public_acls       = true
block_public_policy     = true
ignore_public_acls      = true
restrict_public_buckets = true
}
resource "aws_s3_bucket_versioning" "versioning" {
  bucket = aws_s3_bucket.insecure_bucket.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "encryption" {
  bucket = aws_s3_bucket.insecure_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_notification" "notifications" {
  bucket      = aws_s3_bucket.insecure_bucket.id
  eventbridge = true
}

resource "aws_s3_bucket_lifecycle_configuration" "lifecycle" {
  bucket = aws_s3_bucket.insecure_bucket.id

  rule {
    id     = "archive-old-files"
    status = "Enabled"

    filter {}

    transition {
      days          = 90
      storage_class = "STANDARD_IA"
    }

    abort_incomplete_multipart_upload {
      days_after_initiation = 7
    }
  }
}
resource "aws_s3_bucket" "logs_bucket" {
  bucket = "cloudguard-access-logs-2026"
}

resource "aws_s3_bucket_logging" "logging" {
  bucket = aws_s3_bucket.insecure_bucket.id

  target_bucket = aws_s3_bucket.logs_bucket.id
  target_prefix = "access-logs/"
}
resource "aws_s3_bucket_public_access_block" "logs_access" {
  bucket = aws_s3_bucket.logs_bucket.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

resource "aws_s3_bucket_versioning" "logs_versioning" {
  bucket = aws_s3_bucket.logs_bucket.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "logs_encryption" {
  bucket = aws_s3_bucket.logs_bucket.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "aws:kms"
    }
  }
}

resource "aws_s3_bucket_notification" "logs_notifications" {
  bucket      = aws_s3_bucket.logs_bucket.id
  eventbridge = true
}
resource "aws_s3_bucket_lifecycle_configuration" "logs_lifecycle" {
  bucket = aws_s3_bucket.logs_bucket.id

  rule {
    id     = "manage-old-logs"
    status = "Enabled"

    filter {}

    transition {
      days          = 90
      storage_class = "STANDARD_IA"
    }

    abort_incomplete_multipart_upload {
      days_after_initiation = 7
    }
  }
}