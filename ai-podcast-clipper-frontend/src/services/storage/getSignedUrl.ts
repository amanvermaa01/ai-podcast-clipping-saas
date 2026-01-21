import { GetObjectCommand } from "@aws-sdk/client-s3";
import { getSignedUrl as getS3SignedUrl } from "@aws-sdk/s3-request-presigner";
import { s3 } from "../../config/storage";
import { env } from "~/env";

export async function getFileUrl(key: string) {
  const command = new GetObjectCommand({
    Bucket: env.S3_BUCKET,
    Key: key,
  });

  return await getS3SignedUrl(s3, command, {
    expiresIn: 3600, // 1 hour
  });
}
