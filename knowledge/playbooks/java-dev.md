title: Java programs and Maven or Gradle
keywords: java, jdk, maven, gradle, jar, java programı
1. Install openjdk-17-jdk or openjdk-21-jdk; check java -version.
2. Build with mvn package or the project's gradle wrapper (./gradlew build).
3. Limit memory on small Pis (org.gradle.jvmargs in gradle.properties).
4. Run jars with java -jar app.jar.
Pitfalls: gradle daemons eating RAM.
