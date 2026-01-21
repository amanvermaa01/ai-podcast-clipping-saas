import { PutObjectCommand } from "@aws-sdk/client-s3";
import { s3 } from "../../config/storage";
import { env } from "~/env";

export async function uploadFile(
  key: string,
  buffer: Buffer,
  contentType: string
) {
  const command = new PutObjectCommand({
    Bucket: env.S3_BUCKET,
    Key: key,
    Body: buffer,
    ContentType: contentType,
  });

  await s3.send(command);

  return key;
}
