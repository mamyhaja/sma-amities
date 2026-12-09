import org.nlogo.headless.HeadlessWorkspace;
import java.nio.file.*;

/** Verification du modele avec le moteur officiel NetLogo 7.0.4. */
public class VerifierGTA {
  static void check(HeadlessWorkspace w, String expression) throws Exception {
    if (!Boolean.TRUE.equals(w.report(expression))) throw new AssertionError(expression);
  }
  static Object snapshot(HeadlessWorkspace w) throws Exception {
    return w.report("(list ticks infractions interventions cooperations communications evenements " +
      "relationship-strength house-condition incidents-recents " +
      "(map [a -> [(list who xcor ycor heading action)] of a] sort turtles) " +
      "(map [a -> [(list money savings health energy concentration reputation police-pressure fuel vehicle-condition alerte mission-travail? repos?)] of a] sort protagonistes) " +
      "(map [a -> [inquietude] of a] sort citoyens))");
  }
  public static void main(String[] args) throws Exception {
    var w = HeadlessWorkspace.newInstance();
    Path temp = Files.createTempFile("gta6-world-", ".csv");
    try {
      w.open(Path.of(args[0]).toAbsolutePath().toString(), false);
      for (String scenario : new String[]{"Reference", "Precarite", "Conflit", "Surveillance"}) {
        w.command("set scenario \"" + scenario + "\" set graine 42 setup");
        check(w, "count protagonistes = 2 and count citoyens = 100 and count policiers = 8 and count relations = 1");
        check(w, "all? protagonistes [money = argent-initial and health = 80 and energy = 70 and fuel = 75]");
        check(w, "relationship-strength = relation-initiale and all? protagonistes [police-pressure = pression-initiale]");
        w.command("repeat 300 [go]");
        check(w, "ticks = 300");
        check(w, "all? protagonistes [money >= 0 and savings >= 0 and health >= 0 and health <= 100 and energy >= 0 and energy <= 100 and concentration >= 0 and concentration <= 100 and police-pressure >= 0 and police-pressure <= 100 and fuel >= 0 and fuel <= 100 and vehicle-condition >= 0 and vehicle-condition <= 100]");
        check(w, "securite-ville >= 0 and securite-ville <= 100 and relationship-strength >= 0 and relationship-strength <= 100");
        Object result = snapshot(w);
        w.command("setup repeat 300 [go]");
        if (!result.equals(snapshot(w))) throw new AssertionError("Reproductibilite " + scenario);
        System.out.println("OK " + scenario + " : " + w.report("(list ticks infractions interventions cooperations securite-ville)"));
      }
      w.command("set scenario \"Personnalise\" set argent-initial 0 set relation-initiale 0 set pression-initiale 100 " +
        "set sante-initiale 0 set endurance-initiale 0 set carburant-initial 0 set planque-initiale 0 " +
        "set nombre-pnj 0 set nombre-policiers 0 set event-probability 100 setup repeat 300 [go]");
      check(w, "ticks = 300 and count turtles = 2 and securite-ville >= 0");
      System.out.println("OK extremes : zero ressources, zero PNJ/policiers, evenements 100 %");
      w.command("set nombre-pnj 200 set nombre-policiers 20 set sante-initiale 80 set endurance-initiale 70 " +
        "set carburant-initial 75 set planque-initiale 40 set event-probability 3 set scenario \"Reference\" setup repeat 100 [go]");
      w.command("export-world \"" + temp + "\"");
      w.command("repeat 50 [go]"); Object continued = snapshot(w);
      w.command("import-world \"" + temp + "\" repeat 50 [go]");
      if (!continued.equals(snapshot(w))) throw new AssertionError("Reprise monde");
      System.out.println("OK sauvegarde/reprise : etats et trajectoire identiques sur 50 pas");
      w.command("set nombre-pnj 100 set nombre-policiers 8 set scenario \"Precarite\" setup repeat 100 [go]");
      w.command("export-view \"" + Path.of(args[1]).toAbsolutePath() + "\"");
      // Controles cibles des regles et interactions, hors trajectoire aleatoire.
      w.command("setup ask protagoniste 0 [set health 10 move-to patch 10 12 choisir-action]");
      check(w,"[health] of protagoniste 0 = 22 and [action] of protagoniste 0 = \"Se soigner\"");
      w.command("setup ask protagonistes [move-to patch 12 -12 set money 0 set energy 100 set concentration 100 set police-pressure 100] set relationship-strength 100 random-seed 123 repeat 50 [ask protagonistes [chercher-ressources]]");
      check(w,"cooperations > 0");
      w.command("setup ask protagoniste 0 [set alerte 8] ask policiers [move-to protagoniste 0] ask policiers [patrouiller]");
      check(w,"interventions = 1 and [alerte] of protagoniste 0 = 0");
      w.command("setup set relationship-strength 100 ask protagoniste 0 [move-to patch 0 0 set money 0 set fuel 0 set mission-travail? true choisir-action]");
      check(w, "[action] of protagoniste 0 = \"Chercher un travail\"");
      System.out.println("OK ressources : rechercher un travail sans argent ni carburant");
      System.out.println("OK regles ciblees : soins, cooperation, intervention unique par alerte");
    } finally {w.dispose(); Files.deleteIfExists(temp);}
  }
}
